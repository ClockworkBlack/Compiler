# Debugging and testing Turnip and its compilers

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** a game misrenders, hangs or loses the device on Turnip; a shader is suspected; you need a command-stream capture, a GPU timeline or a test run; you are bisecting a driver package.
> **Read first:** [05](05-turnip-architecture.md) for the full `TU_DEBUG` table, [15](15-turnip-on-android.md) for how a package reaches the phone.
> **Covers:** `src/util/` (`os_misc.c`, `log.c`, `u_debug.c`, `disk_cache_os.c`), `src/util/perf/`, `src/vulkan/runtime/` (`vk_log.c`, `vk_device.c`, `vk_sync.c`, `vk_pipeline_cache.c`), `src/freedreno/vulkan/` (`tu_util.cc`, `tu_device.cc`, `tu_queue.cc`, `tu_cs_breadcrumbs.cc`, `tu_autotune.cc`, `tu_perfetto.cc`, `tu_knl.cc`, `tu_knl_kgsl.cc`, `tu_knl_drm_msm.cc`), `src/freedreno/ir3/`, `src/freedreno/common/freedreno_rd_output.c`, `src/freedreno/decode/`, `src/freedreno/drm-shim/`, `src/freedreno/ci/`, `.gitlab-ci/`, `bin/drm-shim.py`, `docs/`.

## 1. The model in one screen

Every switch is a string read through `os_get_option()`: the environment first, then, on Android only, a system property (`debug.mesa.tu.debug` for `TU_DEBUG`). Almost every switch is read **once per process**, on first use, and then cached. Only the runtime subset of `TU_DEBUG` can change later, through `TU_DEBUG_FILE`.

What a build can tell you depends on its meson `buildtype` (`meson.build`):

| `buildtype` | `MESA_DEBUG` | `NDEBUG` (`b_ndebug=if-release`) | default log level |
|---|---|---|---|
| `debug` | 1 | no | debug |
| `debugoptimized` | 0 | no | info |
| `release` | 0 | yes: asserts, `NIR_DEBUG` and `NIR_SKIP` are compiled out | info |

Driver error text (`vk_errorf()`, `vk_device_set_lost()`) is passed on only when `MESA_DEBUG` is 1 or the app has a debug messenger, and it reaches the log only when `MESA_VK_LOG` is on (section 4).

Locate a bug by moving down the stack and stopping at the first layer whose switch changes the result:

```text
translation layer (DXVK, vkd3d-proton)   its own options, then a capture on another driver
SPIR-V           MESA_SPIRV_DUMP_PATH / MESA_SPIRV_READ_PATH
NIR              NIR_DEBUG=print_*, NIR_SKIP (debug builds), nir_shader_bisect
ir3              IR3_SHADER_DEBUG=disasm,nouboopt,nofp16,spillall..., IR3_SHADER_OVERRIDE_PATH, ir3_shader_bisect
command stream   TU_DEBUG=sysmem / gmem / nobin / nolrz / noubwc / flushall / syncdraw ...
capture          FD_RD_DUMP=enable,full -> cffdump, replay
kernel           msm: devcoredump -> crashdec; KGSL: reset status and errno only
```

A result is only evidence when the caches cannot hand back an old binary (section 8) and the device starts from the same state each run.

## 2. Map

| File | What lives there | Start at |
|---|---|---|
| `src/util/os_misc.c` | Environment and Android property lookup | `os_get_option()`, `os_get_android_option()` |
| `src/util/u_debug.c` | Flag-list parsing | `parse_debug_string()`, `debug_get_bool_option()` |
| `src/util/log.c` | Log destinations, levels, tags | `mesa_log_init_once()`, `logger_android()` |
| `src/vulkan/runtime/vk_log.c` | Vulkan error and message routing | `__vk_errorv()`, `__vk_log_impl()` |
| `src/freedreno/vulkan/tu_util.cc` | `TU_DEBUG`, `TU_DEBUG_FILE`, startup errors | `tu_env_init()`, `tu_env_notify()`, `__vk_startup_errorf()` |
| `src/freedreno/ir3/ir3_compiler.c` | `IR3_SHADER_DEBUG`, override path | `__debug_init()` |
| `src/freedreno/ir3/ir3_shader.c` | Disassembly printing, shader override | `assemble_variant()`, `try_override_shader_variant()` |
| `src/freedreno/common/freedreno_rd_output.c` | rd capture files | `fd_rd_dump_env_init()`, `fd_rd_output_begin()` |
| `src/freedreno/decode/` | `cffdump`, `crashdec`, `replay`, `rddecompiler`, `pgmdump` | `cffdump.c`, `crashdec.c`, `replay.c` |
| `src/freedreno/vulkan/tu_cs_breadcrumbs.cc` | Hang localisation over UDP (off at compile time) | `tu_breadcrumbs_init()` |
| `src/freedreno/vulkan/tu_autotune.cc` | Sysmem or GMEM per render pass | `get_env_config()` |
| `src/freedreno/vulkan/tu_perfetto.cc`, `tu_tracepoints.py` | GPU timeline | `tu_perfetto_init_once()` |
| `src/freedreno/ci/` | dEQP suites, expectations, traces | `deqp-freedreno-a750-vk.toml` |
| `src/freedreno/drm-shim/`, `bin/drm-shim.py` | Running the driver without a GPU | `freedreno_noop.c` |

## 3. How options are read, and when

**Lookup.** `os_get_option()` (`src/util/os_misc.c`) calls `getenv()`. On `DETECT_OS_ANDROID` builds, and only when the variable is unset, it calls `os_get_android_option()`, which builds a property name and asks `__system_property_get` for each prefix in order:

```c src=src/util/os_misc.c
   const char *prefices[] =
   {
      "debug.",
      "vendor.",
#if ANDROID_API_LEVEL < 33
      /* Before Android T, non-prefixed sysprops were allowed */
      "",
#endif
   };
```

The name is `mesa.` plus the variable, lower-cased, with `_` turned into `.`; a variable that already starts with `MESA_` gets no extra `mesa.`. So `TU_DEBUG` is `debug.mesa.tu.debug`, `IR3_SHADER_DEBUG` is `debug.mesa.ir3.shader.debug` and `MESA_SHADER_CACHE_DISABLE` is `debug.mesa.shader.cache.disable`. `ANDROID_API_LEVEL` is fixed at build time from `-Dplatform-sdk-version` (`meson.build`), so a package built for API 33 or later never looks at the bare name. `docs/android.rst` says the bare name is always queried; the source says otherwise. The same doc says `debug.` properties can be set without root and do not survive a reboot `[doc]`. The name buffer is `PROP_NAME_MAX`, redefined to 128 in `os_misc.c` when `ANDROID_API_LEVEL` is 26 or more; the value buffer is bionic's `PROP_VALUE_MAX` (its size is not in the tree `[lead]`: check the NDK's system-properties header).

`os_get_option_secure()` uses `secure_getenv()` where it exists; the SPIR-V dump and replace paths use it. Several debug outputs are also gated on `__normal_user()` (`IR3_SHADER_OVERRIDE_PATH`, `IR3_SHADER_BISECT_DUMP_IDS_PATH`, `MESA_GPU_TRACEFILE`, `MESA_LOG_FILE`).

**Parsing.** Flag lists go through `parse_debug_string()` (`src/util/u_debug.c`): separators are comma, space and newline; **an unknown name is ignored without a message**; `all` sets every flag in the table. `TU_DEBUG=all` therefore turns on `sysmem`, `gmem`, `nobin` and `forcebin` together, which is never a useful run.

**When.** Each subsystem reads its switches once:

| Switches | Read in | When |
|---|---|---|
| `TU_DEBUG`, `TU_DEBUG_FILE`, `FD_RD_DUMP`, `FD_RD_DUMP_PATH` | `tu_env_init()` (`tu_util.cc`), called from `tu_CreateInstance()` | first `vkCreateInstance` of the process (`call_once`) |
| `FD_RD_DUMP_TESTNAME`, `FD_RD_DUMP_FRAMES`, `FD_RD_DUMP_SUBMITS` | `fd_rd_output_init()` (`freedreno_rd_output.c`), from Turnip's device creation | each device, when dumping is enabled |
| `IR3_SHADER_DEBUG`, `IR3_SHADER_OVERRIDE_PATH`, `IR3_SHADER_BISECT_LO` and its siblings | `__debug_init()` (`ir3_compiler.c`) | first `ir3_compiler_create()` |
| `NIR_DEBUG` | `nir_process_debug_variable()` (`nir.c`) | first use, `call_once`; not at all under `NDEBUG` |
| `MESA_GPU_TRACES`, `MESA_GPU_TRACEFILE` | `u_trace_state_init_once()` (`src/util/perf/u_trace.c`) | first trace context |
| `TU_AUTOTUNE_ALGO`, `TU_AUTOTUNE_FLAGS` | `get_env_config()` (`tu_autotune.cc`) | first autotuner, once per process |
| drirc options and their environment overrides | `tu_init_dri_options()` (`tu_device.cc`) | each instance |
| `MESA_LOG*` | `mesa_log_init_once()` (`log.c`) | first log line |

So a property set while the game runs does nothing until the process restarts. The exception is `TU_DEBUG_FILE`: `tu_env_init_once()` watches the file with `os_file_notifier_create()`, and `tu_env_notify()` applies changes to the flags in `tu_runtime_debug_flags` only. A flag checked at record time (`flushall`, `syncdraw`, `nolrz`) affects command buffers recorded after the change, not ones the game recorded earlier and resubmits `[inferred]` from `tu6_emit_flushes()` and `tu_lrz.cc` reading `TU_DEBUG()` while recording. If `TU_DEBUG` itself also sets a runtime flag, `tu_env_init_once()` warns that the file cannot change it.

## 4. Where messages go, and what a release build hides

- **Destination.** `mesa_log_init_once()` picks Android's log when the build has `HAVE_ANDROID_PLATFORM` (any `-Dplatforms` list that includes `android`), stderr otherwise. `MESA_LOG` takes `null`, `file`, `syslog`, `android`, `windbg`, `wait`. `MESA_LOG_FILE=<path>` adds a file, if the process can open it. `MESA_LOG_FILE_AUTO` writes under `/tmp`, which an Android app does not have `[inferred]`.
- **Tags.** Turnip's sources define `MESA_LOG_TAG` as `TU` (`tu_common.h`); the runtime, ir3 and `src/util` keep the default `MESA` (`log.h`). Filter logcat on both tags.
- **Length.** `logger_android()` formats into a 1024-byte buffer and its comment warns that Android can truncate or drop messages. `mesa_log_multiline()` splits text at newlines, so ir3 disassembly survives line by line.
- **Levels.** `MESA_DEFAULT_LOG_LEVEL` is debug only with `MESA_DEBUG`, info otherwise. `MESA_LOG_LEVEL` takes `error`, `warning`, `info`, `debug`. `mesa_logd` lines (for example "TU_DEBUG_FILE: Runtime debug flags change detected") compile to nothing without `MESA_DEBUG` (`src/util/log.h`, `mesa_logd()`), which the root `meson.build` sets to 1 for the `debug` build type only, so no `MESA_LOG_LEVEL` brings them back on a release build; a `MESA_DEBUG` build already logs at debug by default.
- **Vulkan errors are the trap.** `vk_errorf()` and `vk_device_set_lost()` end in `__vk_errorv()`, which calls `__vk_log`. In a build without `MESA_DEBUG`, `__vk_log_impl()` returns at once unless the instance has `enable_debug_logging` (only anv sets it) or a `VK_EXT_debug_utils` or `VK_EXT_debug_report` callback. Even with a callback, the text reaches logcat only when `MESA_VK_LOG` is set, and `src/vulkan/runtime/meson.build` sets it from meson's `debug` option (which meson turns on for the `debug` and `debugoptimized` build types `[lead]`: confirm with `meson configure build`). On a release Turnip, "GPU faulted or hung" therefore reaches the app's messenger at most, never logcat.
- **What always logs.** `__vk_startup_errorf()` (`tu_util.cc`) calls `mesa_loge()` unconditionally, so instance and physical-device failures that use `vk_startup_errorf` are visible; its header comment in `tu_util.h` says otherwise and is stale. `perf_debug()` (`tu_util.h`) logs at warning through `mesa_log()` when `TU_DEBUG=perf` is set (23 call sites at the pin). `TU_DEBUG=startup` logs the parsed `TU_DEBUG` value, the autotune configuration and, through `driLogNonDefaultOptions()`, every drirc option that differs from its default ("drirc: %s=%s").
- **stdout and stderr.** `TU_DEBUG=nir` prints with `fprintf(stderr, ...)` (`tu_shader.cc`), NIR printing and `NIR_SKIP` use stdio, and u_trace writes to stdout without `MESA_GPU_TRACEFILE`. Under an Android app these go wherever the app sends its standard streams, normally nowhere `[lead]`: check with a known print.

## 5. Mesa-wide and runtime switches that matter for a Vulkan driver

| Switch | Effect | Anchor |
|---|---|---|
| `MESA_VK_ABORT_ON_DEVICE_LOSS` | `abort()` at the first device loss, for a native backtrace | `_vk_device_set_lost()` (`vk_device.c`), `vk_queue.c` |
| `MESA_VK_MAX_TIMEOUT` | Caps every wait at N milliseconds (0, the default, means no cap); a wait that hits the cap becomes device loss, "Maximum timeout exceeded!" | `get_max_abs_timeout_ns()` (`vk_sync.c`) |
| `VK_ENABLE_PIPELINE_CACHE` | `false` creates each pipeline cache without an object cache (unless the driver passes `force_enable`; Turnip does not), and then the app's initial data is not loaded either | `vk_pipeline_cache.c` |
| `MESA_SHADER_CACHE_DISABLE` | Mesa's disk cache. Off by default on Android (`disk_cache_enabled()`, `disk_cache_os.c`); `false` turns it on | `disk_cache_enabled()` |
| `MESA_SHADER_CACHE_DIR`, `MESA_SHADER_CACHE_MAX_SIZE` | Where the disk cache lives, its size | `disk_cache_os.c`, `disk_cache.c` |
| `MESA_VK_VERSION_OVERRIDE` | The advertised API version | `vk_util.c` |
| `MESA_VK_TRACE=rmv` | Memory trace; Turnip implements it (`tu_rmv.cc`), though `docs/envvars.rst` lists only RADV | `vk_instance.c` |
| `MESA_SPIRV_DUMP_PATH`, `MESA_SPIRV_READ_PATH` | Write each SPIR-V module as `0x<blake3>.<stage>`; read a replacement of the same name | `spirv_to_nir.c` |
| `NIR_DEBUG`, `NIR_SKIP` | NIR printing, validation; skipping a pass by its macro name. Dead under `NDEBUG` | `nir.c`, `nir.h` |
| `MESA_GPU_TRACES`, `MESA_GPU_TRACEFILE`, `TU_GPU_TRACEPOINT` | u_trace output and which tracepoints | `u_trace.c`, `tu_tracepoints.py` |
| A drirc option name, e.g. `tu_autotune_algorithm` | Overrides the drirc value ("ATTENTION: default value of option %s overridden by environment.") | `src/util/xmlconfig.c` |
| `MESA_DRICONF_EXECUTABLE_OVERRIDE`, `MESA_PROCESS_NAME` | The executable name drirc matches against; `util_get_process_name()` also names rd files when the app gives no name | `xmlconfig.c`, `u_process.c` |

The repository's GameNative container sets `MESA_SHADER_CACHE_DISABLE=false`, `MESA_SHADER_CACHE_MAX_SIZE=512MB` and `TU_DEBUG=noconform,nolrz` `[F7]` (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`; the run used "Turnip Gen8 V30", `kit/wine/ENHANCED.md`). At the pin `noconform` matches nothing: it was removed in `82b868960e0` (written 10 Apr, landed on main 23 Sep 2026, first in 26.3; "Also drop the now redundant noconform TU_DEBUG option"; by then it only enabled multiview, and with it the Vulkan 1.1-and-later feature set, on GPUs without hardware multiview such as the A702), and `parse_debug_string()` drops it silently. `nolrz` is real and turns LRZ off for every render pass. V30 is built on Mesa main of 25 Apr 2026 (`642bed9eba`, `research/adreno-830/notes/verification/custom-drivers.verify.md`), before the removal, and that base still has `noconform` in `tu_debug_options` `[log]`; its only use there, the multiview check in that base's `tu_device.cc`, is already true on the A830 through `has_hw_multiview` in `a7xx_base`, so on V30 the flag is accepted and changes nothing `[inferred]`, unless one of the fork's commits touched it `[lead]`.

## 6. TU_DEBUG as an isolation tool

The flag table belongs to [05](05-turnip-architecture.md#9-tu_debug-and-the-other-variables); this section is about using it. `TU_DEBUG(name)` reads the live value; `TU_DEBUG_START(name)` the value at startup. `docs/envvars.rst` misses about a third of the names at the pin (among them `startup`, `nir`, `perf`, `bos`, `rd`, `hiprio`, `comm`, `computeroundrobin`, `gmem_warmup`); trust `tu_debug_options[]` in `tu_util.cc`.

| Question | Flags | Reading the answer |
|---|---|---|
| Is tiling involved? | `sysmem` | `use_sysmem_rendering()` (`tu_cmd_buffer.cc`) returns before anything else. Bug gone: suspect GMEM load/store, binning or LRZ, see [07](07-turnip-tiled-rendering.md) |
| Does forcing tiling bring it out? | `gmem`, plus `forcebin` | `gmem` is checked only after the hard sysmem reasons (attachments do not fit, empty render area, tessellation, `disable_gmem`, transform feedback without binning, primitives-generated queries), so those passes stay sysmem; the reason is in `force_render_mode_reason`. `forcebin` makes `tu_tiling_config_update_binning()` treat binning as useful, and the tiling code tries to split a pass that is one tile wide or high into two (`tu_util.cc`) |
| Is the binning pass at fault? | `nobin` against `forcebin` | Same tiles, with and without the visibility stream |
| LRZ? | `nolrz`, `nolrzfc` | LRZ off, or only its fast clear off (`tu_lrz.cc`) |
| Compression? | `noubwc` | Not a runtime flag, so set it at start; images then skip UBWC (`tu_image.cc`). Fixes it: a layout or compatibility bug, see [08](08-turnip-images-formats-blits.md) |
| A missing barrier or flush? | `flushall`, then `syncdraw` | `tu6_emit_flushes()` adds every clean and invalidate (`flushall`), or a wait for memory writes, idle and the CP (`syncdraw`, "Wait for GPU to finish after each draw, dispatch, blit"). A fix by `flushall` points at cache maintenance, by `syncdraw` only at ordering |
| GMEM store alignment, 3D-engine loads | `unaligned_store`, `3d_load` | `unaligned_store` has its own CI suite; `3d_load` does not |
| Concurrent binning | `nocb` against `forcecb` | Overrides `drirc.perf.allow_concurrent_binning` in `tu_init_dri_options()` |
| Fragment density map | `nofdm`, `fdm`, `nobinmerging` | |
| Resolves | `noconcurrentresolves`, `noconcurrentunresolves` | |
| Render-pass emulation | `dynamic` | Old render passes become dynamic rendering |
| Compute hangs from scheduling | `computeroundrobin` | Sets `compute_round_robin` in the compiler options (`tu_device.cc`), which makes `tu_shader.cc` set `occupancy_bounded_workgroup_fairness` on each shader; added "to check if games are hanging due to scheduler fairness" `[log]` `3dc789215d3` |
| What does the driver warn about? | `perf` | `perf_debug()` lines such as "VSC draw stream overflow, increasing pitch to %u" |
| Memory per submit | `bos` | `tu_debug_bos_print_stats()` per submit from `tu_queue.cc` |
| Is a command buffer destroyed while running? | `check_cmd_buffer_status` | Start-only (`TU_DEBUG_START`) `[log]` `d05b92d7200` |

`gmem_warmup` (`f5f841333e6`) preallocates VSC pitches of 0x4000 and 0x80000 (plus `VSC_PAD`) against the defaults 0x1000 and 0x4000, about 16 MB on an A740 by its commit message, so the first frames do not grow them: a performance-testing switch, not a fix. `comm` only acts on msm (`tu_drm_set_debuginfo()`).

**`TU_DEBUG_FILE`.** Point it at a file the process can read; write flag names into it while the game runs (`aaf8a8d968b`, `18ac78e5b4c`, `4e762df6643`). Non-runtime names in the file apply at start only. If the directory is deleted, watching stops ("Directory containing TU_DEBUG_FILE (%s) was deleted, stopping watching").

## 7. Locating a bug, layer by layer

1. **Translation layer.** Rule out DXVK or vkd3d-proton with their own switches and, where possible, the same capture on a second driver. A wrong result on both drivers is not Turnip's.
2. **Caches out of the way.** `VK_ENABLE_PIPELINE_CACHE=false`, and leave Mesa's disk cache off (the Android default; the launcher above turns it on). Section 8 says why both.
3. **Tiling and state.** `TU_DEBUG=sysmem`, then the table in section 6. Change one flag per run.
4. **Shaders.** Is it every pipeline or one? `IR3_SHADER_DEBUG=nouboopt`, `nofp16`, `nopreamble`, `noearlypreamble`, `nodescprefetch`, `noaliastex`, `noaliasrt` each disable one optimisation in ir3, and `spillall` spills "as much as possible to test the spiller" (names and help strings in `shader_debug_options[]`, `ir3_compiler.c`). `fullsync` adds "(sy) + (ss) after each cat5/cat6" and `fullnop` "nops before each instruction", which separates missing synchronisation from wrong code. `nofp16` is the only fp16 switch: there is no `fp16` name, so `TU_DEBUG=fp16` is ignored. If one flag fixes it, bisect the shaders (section 8). The outline's "force a safe shader variant" has no switch in the tree: these flags and `IR3_SHADER_OVERRIDE_PATH` are what exist.
5. **NIR.** On a debug or debugoptimized build, `NIR_DEBUG=print_fs` (or another stage) prints after every pass that made progress, and `NIR_SKIP=<pass macro name>` skips a pass. On a release build neither exists.
6. **Command stream.** Capture with `FD_RD_DUMP` and read it with `cffdump` (section 9). `TU_DEBUG=flushall` or `syncdraw` narrows a hang.
7. **Kernel.** On msm, a devcoredump and `crashdec`; on KGSL, the reset status and the errno of the failing call (section 10).

What each answer means: a fix by `sysmem` is a tiling bug or a race that tiling exposes; a fix by `flushall` is cache maintenance; a fix by an `IR3_SHADER_DEBUG` flag is a compiler optimisation or its scheduling; nothing helps and the fault is a GPU page fault: look at the faulting address in the dump. Mesa's debugging guide adds that "The bisected commit may expose rather than cause the issue" (`docs/graphics-debugging/debugging-misrenderings-crashes.rst`).

## 8. Shaders: dump, replace, bisect, and the caches in the way

- **ir3 disassembly.** `IR3_SHADER_DEBUG=disasm` (all stages) or `vs`, `fs`, `cs`, `internal`. `assemble_variant()` (`ir3_shader.c`) logs "Native code%s for unnamed %s shader %s with blake3 %s:" and the disassembly at info through `mesa_log_multiline()`, so it reaches logcat. The blake3 covers the binary plus `double_threadsize`.
- **Replacing one shader.** `IR3_SHADER_OVERRIDE_PATH=<dir>`: `try_override_shader_variant()` reads `<dir>/<blake3>.asm`, assembles it with `ir3_parse()`, and calls `exit(1)` on "Failed to parse %s" or "Failed to assemble %s". Between `@fullsyncstart` and `@fullsyncend` the assembler puts a `nop` with `(ss)(sy)` before every instruction, and between `@fullnopstart` and `@fullnopend` a `nop` repeated five times (`ir3_lexer.l`, `ir3_parser_support.h`), so a replacement can test synchronisation in one region. Setting the path also adds `nocache` in `__debug_init()`.
- **ir3 shader bisect.** `ir3_shader_bisect.c` reads `IR3_SHADER_BISECT_DUMP_IDS_PATH`, `IR3_SHADER_BISECT_LO`, `IR3_SHADER_BISECT_HI`, `IR3_SHADER_BISECT_DISASM`; the ID is the shader's `cache_key` plus the variant id, in hex. `ir3_shader_bisect.py` runs `dump-ids` and then `bisect`, asks good, bad or retry for each run, and sets `MESA_SHADER_CACHE_DISABLE=1`. **`ir3_shader_bisect_select()` has no caller at the pin**: you add the call yourself around the code you suspect, as `b101aecb03e` (written 18 Feb, landed 3 Aug 2025) describes; only the disassembly selector is wired up. Fixes since: `f601aa5ce75`, `29fe1323951`, `09a71809e06`, `2af9c035fd9`.
- **NIR shader bisect.** `nir_shader_bisect.c` (`NIR_SHADER_BISECT_LO`, `NIR_SHADER_BISECT_HI`, blake3 hex) with `nir_shader_bisect.py`. `nir_shader_bisect_select()` also has no caller. The .c comment names the cache variable `MESA_SHADER_DISABLE_CACHE`; the real one is `MESA_SHADER_CACHE_DISABLE`.
- **SPIR-V.** `MESA_SPIRV_DUMP_PATH` writes "%s/0x%s.%s"; `MESA_SPIRV_READ_PATH` loads a replacement with the same name (`docs/spirv/index.rst`). `MESA_SPIRV_FAIL_DUMP_PATH` keeps the modules that fail to translate.

**Why the caches defeat all of this.** Turnip compiles through its own pipeline cache (`tu_pipeline_cache_lookup()`, `tu_pipeline_cache_insert()`). `tu_hash_shaders()` and `tu_hash_compute()` (`tu_pipeline.cc`) mix `ir3_shader_debug_hash_key()` into the key, and that key masks out `vs` to `cs`, `disasm`, `optmsgs`, `nocache`, `internal`, `schedmsgs` and `ramsgs` (`ir3_compiler.h`). A cached pipeline is therefore reused with no disassembly printed and no override applied. Turnip sets `.disable_cache = true` for ir3, so `IR3_SHADER_DEBUG=nocache` does nothing in Turnip `[inferred]`. For printing, overriding and bisecting, run with `VK_ENABLE_PIPELINE_CACHE=false` and the disk cache off. The flags that change code (`nouboopt`, `spillall`) are in the key, so they do get fresh binaries.

## 9. Command-stream capture: rd files and the decode tools

**Capture.** `FD_RD_DUMP` (`fd_rd_dump_env_init()`, `src/freedreno/common/freedreno_rd_output.c`) takes `enable`, `combine`, `full`, `trigger`; any of the last three implies `enable`. `TU_DEBUG=rd` sets enable too. Other switches:

| Switch | Meaning |
|---|---|
| `FD_RD_DUMP_PATH` | Output directory. Default `/data/local/tmp` on Android, `/tmp` elsewhere; an app process may not be able to write the Android default `[lead]` |
| `FD_RD_DUMP_FRAMES`, `FD_RD_DUMP_SUBMITS` | Ranges such as `100-110,200`; a string that does not parse logs "failed to parse dump range" and dumps nothing |
| `FD_RD_DUMP_TESTNAME` | Prefix for the file names |
| `trigger` | Creates `<name>_trigger` (mode 0600); write N to dump the next N submits, -1 for "until disabled", anything else to stop |

Turnip names its output "tu_<app>.<engine>_instance<i>_device<d>" (`tu_device.cc`), falling back to `util_get_process_name()` and "unknown-engine". Per-submit files are "<name>_frame%.5d_submit%.5d.rd" and are gzip data despite the extension; `combine` writes one "<name>_combined.rd.gz". `queue_submit()` (`tu_queue.cc`) writes the chip id, a "tu-dump" command name, every buffer's address, the contents of buffers marked for dumping (all of them with `full`) and the command-stream addresses; with `full` it first waits for the previous submit.

The frame number is `vk.current_frame`, and only `wsi_common_queue_present()` (`src/vulkan/wsi/wsi_common.c`) advances it. Turnip enables Mesa's WSI only for Wayland, XCB, Xlib or display (`TU_USE_WSI_PLATFORM`, `tu_wsi.h`); on an Android-only build presentation never passes through it, so every file says frame 0 and `FD_RD_DUMP_FRAMES` selects nothing useful `[inferred]`. Use `FD_RD_DUMP_SUBMITS` or the trigger file there.

`tu_dump_bo_init()` is called from the msm, virtio and KGSL back ends since `6615cbfeaf0` (13 Dec 2024, "Make userspace RD dump generic"). `docs/drivers/freedreno.rst` still says the dump is integrated only in the msm back end: that sentence is stale.

**Decode** (built with `-Dtools=freedreno`; needs libxml2, and lua and libarchive for `cffdump` and `crashdec`):

- `cffdump` decodes rd files: `-s` summary, `-a` all registers per draw, `-F`/`-S`/`-E` frames, `-D` one draw, `--dump-shaders`, `--textures`, `-L` a lua script, `-q` queries with `--query-compare` (binning against GMEM or bypass per draw), `--once`.
- `replay` re-executes a capture on real hardware, one binary per kernel driver (`replay-kgsl`, `replay-msm` when several are built). Its comment says KGSL has no user IOVAs, so it pre-allocates a 1 GiB buffer and hopes it lands at the same address; it opens `/dev/kgsl-3d0`, and its command-stream override file on KGSL is `/sdcard/Download/cmdstream_override.rd`. Whether an unrooted adb shell may open the KGSL node was not checked `[lead]`.
- `rddecompiler` turns a capture into source code that regenerates it, built against `generate-rd.cc`, for minimal reproducers.
- `pgmdump`, `pgmdump2` and `dumpregs` are built too; they were not read for this file.

## 10. Faults, hangs and device loss

**When the driver notices.** The runtime calls the back end's `device_check_status` hook (`tu_device_check_status()`, `tu_knl.cc`) after fence, semaphore and queue-idle waits (`vk_fence.c`, `vk_semaphore.c`, `vk_queue.c`).

| Back end | Check | Message |
|---|---|---|
| msm | `msm_device_check_status()` compares `MSM_PARAM_FAULTS` with the last count | "GPU faulted or hung"; "submit failed: %m" on a failed submit |
| virtio | Same parameter through the virtual GPU | Same messages |
| KGSL | `kgsl_device_check_status()` reads `KGSL_PROP_GPU_RESET_STAT` per real queue; anything but `KGSL_CTX_STAT_NO_ERROR` or `KGSL_CTX_STAT_INNOCENT_CONTEXT_RESET_EXT` is device loss | "Failed to get GPU reset status", "GPU faulted or hung" |
| KGSL waits | `kgsl_timestamp_error()`: `ETIMEDOUT` is `VK_TIMEOUT`; `EDEADLK`, `EPROTO` (faulted), `ENOENT` (context detached) are device loss; others `VK_ERROR_UNKNOWN` | "KGSL timestamp %s failed: context %u, timestamp %u, errno %d (%s)" |
| KGSL submit | | "submit failed: %s" |

Remember section 4: on a release build these strings are not in logcat. `MESA_VK_ABORT_ON_DEVICE_LOSS=1` turns the first loss into an abort with a native backtrace, and `MESA_VK_MAX_TIMEOUT` turns an endless wait into a loss.

**msm crash dumps.** On a fault or hang the DRM driver saves a core to `/sys/devices/virtual/devcoredump/**/data`; `crashdec -f crash.devcore` decodes it and marks the "ESTIMATED CRASH LOCATION", which is usually past the real culprit (`docs/drivers/freedreno.rst`). `crashdec -m` decodes CP_NOP string markers; `-S` exports a "snapshot" format "used by internal tooling" (`a05b6e293cf`), whose header `snapshot.h` says it is based on KGSL's; gen8 support arrived in `f0db87c0a43` (written 14 Oct, landed 20 Nov 2026). The kernel's own rd and hangrd debugfs files (`replay.c` comment) are the msm route to full captures. Nothing in the tree takes a crash dump from KGSL or reads one, so on the phone a GPU hang leaves only the reset status and errno above `[inferred]`; whether an unrooted adb shell can read any KGSL crash state is a `[lead]`.

**Breadcrumbs.** `tu_cs_emit_pkt7()` (`tu_cs.h`) calls `tu_cs_emit_sync_breadcrumb()` (`tu_cs_breadcrumbs.cc`), which marks draw, dispatch and blit packets and sends progress over UDP, stopping at a chosen breadcrumb with a prompt on stdin. It is **compiled out**: `#define TU_BREADCRUMBS_ENABLED 0`, so `TU_BREADCRUMBS` is ignored until you rebuild with 1. The value is "%[^:]:%d,break=%u:%u" (host, port, breadcrumb, count); anything else prints "Wrong TU_BREADCRUMBS value". It only works in `TU_CS_MODE_GROW` streams, and its prompt on stdin makes it a Linux-board tool.

**Stale registers.** `TU_DEBUG_STALE_REGS_RANGE` ("%x,%x") and `TU_DEBUG_STALE_REGS_FLAGS` (`cmdbuf`, `renderpass`, `inverse`; default `cmdbuf`) make `tu_init_dbg_reg_stomper()` (`tu_device.cc`) overwrite registers with garbage, which exposes state the driver forgot to emit. The CI suite for it is commented out in `deqp-freedreno-a750-vk.toml` ("constant gpu hangs").

## 11. Performance: u_trace, Perfetto, counters and autotune

**u_trace.** `MESA_GPU_TRACES` (`config_control[]`, `u_trace.c`) takes `print`, `print_csv` (missing from `docs/u_trace.rst`), `print_json`, `perfetto` (only with `-Dperfetto=true`), `markers`, `indirects` and `ranges` (`b9bd544fca5`). `MESA_GPU_TRACEFILE` names the output; since October 2026 it expands `%p` (process), `%i` (context) and compresses a `.gz` name (`cf480b99fc4`, `20375a6bbf8`, `fb0b92abd28`). Without it, output goes to stdout. `TU_GPU_TRACEPOINT=-blit,+render_pass` toggles tracepoints; `draw` and `secondary_cmd_buffer` are off by default (`tu_tracepoints.py`). The `render_pass` end event carries `tiledRender`, `forceRenderModeReason`, `drawCount`, `avgPerSampleBandwidth` and the LRZ status and disable reasons, so a trace answers "why did this pass run in sysmem" without a debugger. `u_trace_gather.py` and `u_trace_compare.py` (`src/util/perf/`) compare two runs.

**Perfetto.** Needs `-Dperfetto=true`. `tu_perfetto_init_once()` registers the render-stage source as "gpu.renderstages" on Android ("Android tooling expects this data source name") and "gpu.renderstages.msm" elsewhere, plus "gpu.memory.msm"; `docs/perfetto.rst` lists only the `.msm` names. Trace commands are recorded only while a session is active, so for a game that reuses command buffers set `MESA_GPU_TRACES=perfetto` before start (`docs/perfetto.rst`). `util_perfetto_init()` uses Perfetto's system backend; whether an app process on an unrooted user build may register as a producer is a `[lead]`.

**Counters.** None on the phone. The KGSL back end sets `is_perf_cntr_selectable = false` ("KGSL doesn't allow writing the perf counter selector"), and `tu_device.cc` clears it for every chip above a7xx (`c2708afbc7e`, 14 Apr 2026). `VK_KHR_performance_query` needs it together with `TU_DEBUG=perfc` or `perfcraw`, and the autotune flag `preempt_optimize` needs it too (`get_supported_mod_flags()`). `fdperf` and the PPS producer (`fd_pps_driver.cc`) open a DRM device and `/dev/mem` or the devicetree, and `docs/perfetto.rst` says the producer needs root. On an A830 under KGSL, the u_trace timeline and pipeline statistics (`tu_GetPipelineExecutableStatisticsKHR()`, names in `src/util/shader_stats.xml`) are what remain.

**Autotune.** `get_env_config()` takes `TU_AUTOTUNE_ALGO` first, then drirc `tu_autotune_algorithm`: `bandwidth` (the `DEFAULT`), `profiled`, `profiled_imm`, `prefer_sysmem`, `prefer_gmem`; an unknown name warns and uses the default. `TU_AUTOTUNE_FLAGS`: `big_gmem`, `tune_small`, `preempt_optimize`. `00-turnip-defaults.conf` sets `prefer_sysmem` for engines matching "DXVK|vkd3d", so every DXVK and vkd3d-proton game starts biased to sysmem: a GMEM bug may not show until `TU_DEBUG=gmem`. Its internal log macros (`TU_AUTOTUNE_DEBUG_LOG_BASE` and siblings) are 0 at compile time; the reasons it forced a mode reach the trace through `forceRenderModeReason` (`df96a4daa7a`).

**gpuvis.** `-Dgpuvis=true` writes CPU markers to the tracefs `trace_marker` (`gpuvis_trace_utils.h`); `docs/gpuvis.rst` describes Linux and SteamOS capture only.

## 12. Tests

**CI at the pin** (`src/freedreno/ci/gitlab-ci.yml`). Turnip hardware jobs: `a618-vk`, `a618-vk-asan`, `a660-vk`, `a660-vk-full`, `a702-vk`, `a750-vk` (with vkd3d-proton tests), and `a618-android` (Cuttlefish with `drm_nctx_guest_angle`, suite `tu-android`), plus the manual `a618-android-cts` and the restricted-trace jobs. **No A8xx job exists**, and the KGSL back end is only compiled (the `debian-no-libdrm` build), never run, so nothing upstream tests the phone's combination of chip and kernel.

`deqp-freedreno-a750-vk.toml` shows how CI multiplies coverage with debug flags: the base run sets `tu_enable_softfloat32` as an environment variable (a drirc override); `gmem-` runs `TU_DEBUG=gmem,forcebin,forcecb` ("Autotuner forces sysmem on most CTS tests"); `gmem-unaligned-` adds `unaligned_store`; `gmem-cb-` plain `gmem`; `bypass-` `sysmem`; `dynamic-` `dynamic`; `multiq-` `tu_emulate_second_queue`. The spill run (`IR3_SHADER_DEBUG=spillall`) is disabled because it crashed the board into "Sahara mode".

**Running the same locally.** `.gitlab-ci/deqp-runner.sh` shows the command: `deqp-runner suite --suite <toml> --output <dir> --baseline <fails> --flakes <file> --skips <file> --jobs N`, plus `--fraction`, `--fraction-start` and `--shader-cache-dir`. Expectation files are gathered for the prefixes `all`, the driver name and `GPU_VERSION` (for example `freedreno-a750`): `<prefix>-fails.txt` (lines `test,Fail`; prefixed runs appear as `gmem-dEQP-VK...`; see `freedreno-a750-fails.txt`), `<prefix>-flakes.txt`, `<prefix>-skips.txt`, and `<prefix>-slow-skips.txt` outside `full` jobs. `docs/ci/index.rst` asks maintainers to add flakes that CI reports as NEW to the driver's flakes file; how deqp-runner itself scores each outcome is in its own documentation, not in this tree `[lead]`. `android-deqp-runner.sh` pushes the binaries to `/data/deqp` and runs them from `adb shell`; on an unrooted phone the test binary would load the system driver, not a package, so dEQP against a user package needs a rooted or development device `[inferred]`.

**Compiler changes.** shader-db in CI is GL only (`.gitlab-ci/run-shader-db.sh`) and `fossils.yml` has no freedreno entries. No Turnip fossil set is in the tree. Replaying your own Fossilize captures under drm-shim (below) and comparing pipeline statistics is the obvious substitute, but nothing in the tree does it `[lead]`.

**Unit tests** (`-Dbuild-tests=true`, `meson test -C build --suite freedreno`): cffdump and crashdec reference decodes, `checkregs` per a6xx/a7xx/a8xx, `ir3_disasm`, `ir3_delay_test`, `fd5_layout`, `fd6_layout`, `check-xml-includes`, `tu symbols check`.

**drm-shim.** `-Dtools=drm-shim` builds `libfreedreno_noop_drm_shim.so`, which fakes a DRM msm device (`DRM_MSM_GEM_SUBMIT` is a no-op in `freedreno_noop.c`) so the driver can start, compile shaders and submit to nothing without a GPU. Inside `meson devenv`, `bin/drm-shim.py a830 <command>` sets `LD_PRELOAD` and `FD_GPU_ID`; `-d` adds `IR3_SHADER_DEBUG=disasm`. Targets come from the generated `freedreno_shim_targets.py`, built from `freedreno_devices.py` (`f1cf7ad1cc4`, `ffb5da1b935`); `FD_CHIP_ID` takes an exact hex chip id, `FD_GPU_ID` a number (default 630). The shim prefers drm/msm table entries over KGSL ones, and since `63feb84b01c` reports the chip id drm/msm reports for the A830. It exercises the msm back end, never KGSL. `-Dtu-build-id` (`5943d01e862`, June 2026) lets an x86 drm-shim build share a shader cache with an arm64 build.

## 13. Bisecting a driver package on a phone

The loop, with what the source says about each step ([15](15-turnip-on-android.md) has the build and package details):

1. **Reproduce on a known pair.** Two packages that differ only in the Mesa commit: same build options, same `buildtype`, same NDK. Record the commit in each package's name.
2. **Make the cache honest.** Turnip's `pipelineCacheUUID` hashes the build id (`tu_device_get_cache_uuid()`), so a new package normally invalidates old pipeline caches. With `-Dtu-build-id` set to a constant, two different compilers share one cache and the newer package can run the older binaries: never set it while bisecting, or bump `tu_override_graphics_shader_version`. Keep `VK_ENABLE_PIPELINE_CACHE=false` and the disk cache off in the test container.
3. **Shrink the search first.** One run each with `TU_DEBUG=sysmem`, `nolrz`, `noubwc`, `flushall` and two or three `IR3_SHADER_DEBUG` flags narrows the subsystem, and `git log -- <dir>` narrows the range.
4. **Bisect.** `git bisect start <bad> <good> -- src/freedreno src/compiler src/vulkan src/util`, build one package per step, install it under a new name, and run the same scene from a cool phone (this repository's rule, `research/STATE.md`). Save logcat and any file outputs per step.
5. **Confirm.** Revert the found commit on the bad tip and rebuild. Remember the warning that a found commit may expose rather than cause the bug.
6. **Hand off.** A rd capture of the bad frame (`FD_RD_DUMP=enable,full`, by submit range) lets someone with a board replay it.

## 14. RenderDoc, validation and capture replay

Turnip has no RenderDoc integration of its own: `vk_instance_start_renderdoc_capture()` (`vk_instance.c`) has no caller in the tree at the pin (zink has its own RenderDoc code in `zink_screen.c`). `docs/graphics-debugging/debugging-misrenderings-crashes.rst` covers `ENABLE_VULKAN_RENDERDOC_CAPTURE=1` and gfxreconstruct replay flags. The Khronos validation layer is outside Mesa; installing any layer or app debug messenger has one Mesa-side effect worth knowing: in a release build it is the only way the text of `vk_errorf()` and device-loss messages is delivered (section 4).

## Invariants

- **I1.** Switches are read once per process. `tu_env_init()`, `__debug_init()`, `nir_process_debug_variable()` and `u_trace_state_init_once()` all run under `call_once` or `util_call_once`. Symptom when ignored: a property changed mid-session "does nothing".
- **I2.** The environment wins over properties (`os_get_option_internal()` only falls back when `getenv()` returns NULL). Symptom: a launcher's container variable silently overrides `debug.mesa.*`.
- **I3.** Debug output changes no cache key unless it changes code: `ir3_shader_debug_hash_key()`. Symptom: no disassembly, no override, no bisect effect on cached pipelines.
- **I4.** `use_sysmem_rendering()` checks `TU_DEBUG(SYSMEM)` first and `TU_DEBUG(GMEM)` only after the hard reasons. Symptom: a "forced GMEM" run that still has sysmem passes.
- **I5.** Only `wsi_common_queue_present()` advances `vk.current_frame`. Symptom: frame-based capture switches select nothing on an Android-only build.
- **I6.** `__vk_log_impl()` drops messages without `MESA_DEBUG` unless a messenger exists or the driver sets `enable_debug_logging` (Turnip does not). Symptom: empty logcat at a device loss.

## Pitfalls

- **P1.** Trusting `docs/envvars.rst` for flag names: it omits many `TU_DEBUG` and `IR3_SHADER_DEBUG` names and lists `nopreamble` twice. Read `tu_debug_options[]` and `shader_debug_options[]`.
- **P2.** A misspelt or removed flag is accepted silently (`parse_debug_string()`); `noconform` has been dead since `82b868960e0` (landed 23 Sep 2026, first in 26.3; a build from main before that, V30 included, still accepts it). Start with `TU_DEBUG=startup,<flags>` and read the logged hex value.
- **P3.** Bisecting with caches on (section 8), or with a fixed `-Dtu-build-id` (`5943d01e862`).
- **P4.** Expecting `NIR_DEBUG`, `NIR_SKIP` or `schedmsgs`/`ramsgs` in a release package: `NDEBUG` and `MESA_DEBUG` remove them.
- **P5.** Reading a sysmem-only result as "GMEM is fine": DXVK and vkd3d engines get `prefer_sysmem` from `00-turnip-defaults.conf`, and CI forces `gmem,forcebin,forcecb` for the same reason.
- **P6.** Calling `ir3_shader_bisect.py` and expecting it to work out of the box: `ir3_shader_bisect_select()` must be wired in first, and the tool was still being fixed in May 2026 (`29fe1323951`, "crashing out when too many shaders get bisected").

## How to change it

- **A new `TU_DEBUG` flag:** add the enum bit in `tu_util.h`, the name in `tu_debug_options[]`, the flag to `tu_runtime_debug_flags` only if every use reads `TU_DEBUG()` at record time, and the line in `docs/drivers/freedreno.rst` or `docs/envvars.rst`. Exemplar: `3dc789215d3` (`computeroundrobin`) or `f5f841333e6` (`gmem_warmup`).
- **A new CI variant:** a `[[deqp]]` block with a `prefix`, `fraction` and `[deqp.env]` in the suite toml, plus expectations for the prefixed names. Exemplar: the blocks in `deqp-freedreno-a750-vk.toml`.
- **A new tracepoint field:** `tu_tracepoints.py`, then the emitting code; check with `MESA_GPU_TRACES=print`.
- Commits that an AI helped with carry `Assisted-by: LLM` or `Generated-by: LLM` and go upstream only through the owner ([AI rules](../00-ai-rules.md#mesa)).

## How to check

```sh
# the phone, over adb, for an app that loads a Turnip package; restart the app after each change
adb shell setprop debug.mesa.tu.debug startup,sysmem
adb shell setprop debug.mesa.log.level debug
adb logcat -s TU MESA
```

`MESA_LOG_LEVEL` maps to `debug.mesa.log.level`, not `debug.mesa.mesa.log.level`, because `os_get_android_option()` adds `mesa.` only to names that do not start with `MESA_`. A pass: logcat shows "TU_DEBUG=0x..." with the bits you set (`tu_env_init_once()`), unless the launcher's environment sets `TU_DEBUG`, which wins (I2). On a Linux board: `meson test -C build --suite freedreno`, and `deqp-runner suite` as in section 12 with no unexpected results.

## In flux at the pin

- u_trace output files: per-process, per-context and gzip, all 5 Oct 2026 (`cf480b99fc4`, `20375a6bbf8`, `fb0b92abd28`, `69ae25849f6`).
- Autotune lifetime fixes in November 2026 (`7c9b2268a84`, `bda4a67701d`, `82faea4f58c`, `ddccd844257`); re-read `tu_autotune.cc` before relying on its statistics.
- drm-shim targets taken from the device table, 11 Nov 2026 (`f1cf7ad1cc4`, `ffb5da1b935`, `63feb84b01c`).
- crashdec gen8 support, 14 Oct 2026 (`f0db87c0a43`); the gen8 perf counter path moved to the kernel (`c2708afbc7e`).

## Terms

- **rd file:** freedreno's capture of command streams and buffers, written by `fd_rd_output`.
- **devcoredump:** the kernel's GPU crash core on DRM msm; read by `crashdec`.
- **runtime flag:** a `TU_DEBUG` name in `tu_runtime_debug_flags`, changeable through `TU_DEBUG_FILE`.
- **sysmem / GMEM:** direct rendering to memory against tiled rendering in on-chip memory ([07](07-turnip-tiled-rendering.md)).
- **drm-shim:** an `LD_PRELOAD` library that fakes a kernel driver.

## Not covered

The full `TU_DEBUG` table ([05](05-turnip-architecture.md)); FD_MESA_DEBUG for the GL driver; piglit (GL only); the restricted traces (`traces-freedreno.yml`, which run through ANGLE or zink); the Khronos validation layer's own options; Perfetto's Android producer permissions and the value of `PROP_VALUE_MAX` (not in the tree). `cffdump` lua scripting and `rddecompiler` output were not read in depth. Unverified: whether an unrooted adb shell can open `/dev/kgsl-3d0` or write where `FD_RD_DUMP_PATH` points by default.

<!-- anchors-ignore: freedreno_shim_targets.py tu_drirc.c tu_drirc.h | generated at build time -->
