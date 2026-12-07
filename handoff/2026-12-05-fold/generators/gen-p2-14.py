import json
OUT = "/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-14.jsonl"
PIN = "/tmp/claude-0/s/413540291416/scratchpad/expert-src/mesa"
S = lambda sec: f"[expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), {sec}"
SB = lambda sec: f"[01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), \"{sec}\""
src = "src: Mesa pin d6cc2dc2e4 (expert-src/mesa, clean): "
D = []
def fold(sid, link, kind, cells, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": link, "kind": kind, "cells": cells, "checked": checked}
    if marks: d["marks"] = marks
    D.append(d)
def foldp(sid, link, parts, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": link, "parts": parts, "checked": checked}
    if marks: d["marks"] = marks
    D.append(d)
def held(sid, same, checked): D.append({"staged": sid, "action": "held", "same_as": same, "checked": checked})
def hold(sid, reason): D.append({"staged": sid, "action": "hold", "reason": reason})
def dp(fact, source, label="[doc]"): return {"kind": "D", "cells": {"fact": fact, "label": label, "source": source}}

# ---------- data: the hand slice ----------
fold("WKD1", 12, "D", {"fact": "Mesa at the pin (`d6cc2dc2e4`, 3 Dec 2026) builds only with Meson 1.7.0 or newer (`meson_version : '>= 1.7.0'`) and defaults to `buildtype=debugoptimized` and `b_ndebug=if-release` (`project()` in `meson.build`); Turnip needs no LLVM.", "label": "[doc]", "source": S("section 1")},
     src + "meson.build lines 4-14 (meson_version '>= 1.7.0', buildtype=debugoptimized, b_ndebug=if-release); no llvm in src/freedreno/meson.build or src/freedreno/vulkan/meson.build, and freedreno is not in with_driver_using_cl (meson.build 1031-1038). Staged text as is.")
foldp("WKD2", 12, [
    dp("At Mesa's pin (`d6cc2dc2e4`, 3 Dec 2026) the KGSL kernel interface Turnip uses on Android is a private copy, `src/freedreno/vulkan/msm_kgsl.h`, not under `include/`.", S("section 2")),
    dp("Mesa's pinned tree (`d6cc2dc2e4`, 3 Dec 2026) carries the Vulkan headers at `VK_HEADER_VERSION` 368 (`include/vulkan/vulkan_core.h`).", S("section 2"))],
    src + "src/freedreno/vulkan/msm_kgsl.h exists, no msm_kgsl* under include/; include/vulkan/vulkan_core.h line 64 '#define VK_HEADER_VERSION 368'. Split in two: the two facts stand apart.")
foldp("WKD3", 12, [
    dp("Turnip at Mesa's pin (`d6cc2dc2e4`) compiles one kernel back end per entry of the `freedreno-kmds` build option, which defaults to `msm` alone (`meson.options`): `kgsl` adds `tu_knl_kgsl.cc` and `-DTU_HAS_KGSL`, `msm` adds the DRM files and libdrm (`src/freedreno/vulkan/meson.build`); a package without `kgsl` in that list has no KGSL back end.", S("section 3")),
    dp("Turnip's sources at Mesa's pin (`d6cc2dc2e4`) are C++ templated over the GPU generation and instantiated for A6xx, A7xx and A8xx (`__FD_GPU_GENS`, `src/freedreno/common/freedreno_common.h`).", S("section 3"))],
    src + "src/freedreno/vulkan/meson.build lines 130-143 (kgsl: -DTU_HAS_KGSL, tu_knl_kgsl.cc; msm: -DTU_HAS_MSM, tu_knl_drm_msm.cc, tu_knl_drm.cc, dep_libdrm); meson.options 208-214 (freedreno-kmds default ['msm']); freedreno_common.h line 20 '__FD_GPU_GENS A6XX, A7XX, A8XX'. Staged as 'report'; now read at the source. Split in two; the msm default added from meson.options (it is what makes kgsl a must for a phone package, the slice's Belongs-to).")
foldp("WKD4", 12, [
    dp("In Mesa at the pin (`d6cc2dc2e4`) `with_mesa_ndebug` is true for `buildtype=release` under the default `b_ndebug=if-release`, so a release build drops assertions; `docs/meson.rst` says `b_ndebug` defaults to false and a release build keeps them, and the source (`meson.build`) wins.", S("section 4")),
    dp("Mesa at the pin (`d6cc2dc2e4`) defines `MESA_DEBUG` as 1 only for `buildtype=debug` (`with_mesa_debug`; 'debugoptimized is not included on this one', `meson.build`).", S("section 4"))],
    src + "meson.build line 64 (with_mesa_ndebug), 61 (with_mesa_debug), 1253-1255 (MESA_DEBUG define and comment); docs/meson.rst 455-459 ('false (the default) ... setting the latter to release will not turn off assertions'). Split in two.")
foldp("WKD5", 12, [
    dp("In a release (`NDEBUG`) Mesa build (pin `d6cc2dc2e4`) the `NIR_DEBUG` variable, `NIR_SKIP` and ir3's validators (`ir3_validate()`, `ir3_ra_validate()`) are compiled out (`src/compiler/nir/nir.h`, `src/freedreno/ir3/`).", S("section 4")),
    dp("Mesa's `mesa_logd()` prints only in a `buildtype=debug` build (`MESA_DEBUG`); otherwise it compiles to nothing (`src/util/log.h`, pin `d6cc2dc2e4`).", S("section 4"))],
    src + "nir.h 68-71 (NIR_DEBUG(flag) false under NDEBUG), 5384-5420 (#ifndef NDEBUG block holding should_skip_nir's NIR_SKIP read; the #else stub returns false); ir3_validate.c 643 and ir3_ra_validate.c 705 (#ifdef NDEBUG -> VALIDATE 0); util/log.h 79-83 (#if MESA_DEBUG mesa_logd). Staged as 'report'; now read at the source. Split in two. Twin outside this list: WHD3 (expert-mesa-link2) holds NIR's debug-only checks.")
fold("WKD6", 12, "D", {"fact": "Mesa refuses `b_lto=true` unless `-Dallow-broken-lto=true` ('Building Mesa with LTO is not supported', `meson.build`), since `cb571550cc6` (committed 4 Feb 2026; in the pin `d6cc2dc2e4`); an LTO build's version string carries `-lto`.", "label": "[doc]", "source": S("section 4")},
     src + "meson.build 47-54 (project_version += '-lto'; error unless allow-broken-lto); git log cb571550cc6: author 3 Feb, commit 4 Feb 2026, 'mesa: Prevent building with LTO'.")
fold("WKD7", 12, "D", {"fact": "Mesa's Linux hardware jobs for Turnip (pin `d6cc2dc2e4`) test the `debian-arm64` build, whose `.meson-arm` base sets `BUILDTYPE: \"debugoptimized\"`, so conformance runs with assertions on; the Android (Cuttlefish) jobs install the `debian-android` build (`BUILDTYPE: debug`), and only the performance jobs take a release build (`S3_ARTIFACT_NAME: mesa-arm64-default-release`).", "label": "[doc]", "source": S("section 4")},
     src + ".gitlab-ci/build/gitlab-ci.yml 446-453 (.meson-arm BUILDTYPE debugoptimized), 512-516 (debian-arm64 extends .meson-arm); .gitlab-ci/lava/gitlab-ci.yml 41 and ci-tron/gitlab-ci.yml 184 (mesa-arm64-default-debugoptimized); src/freedreno/ci/gitlab-ci-inc.yml 206-223 (performance: release artifact); .gitlab-ci/lava/gitlab-ci.yml 204-218 (.lava-arm64-test-android needs debian-android for the guest; added: the staged line said only 'the debian-arm64 build'). Folded the hardware-job half only: the staged line's second fact (every CI build adds -D werror=true, -Wl,--fatal-warnings and fails on 'Missing dep:', .gitlab-ci/meson/build.sh 220-252, read and true) is about Mesa's own build checks and bears on no package on the phone.")
fold("WKD8", 12, "D", {"fact": "Mesa's `platform-sdk-version` build option defaults to 35 (min 25, 'Default: Android15 version', `meson.options` at the pin `d6cc2dc2e4`), while `docs/android.rst`'s example build passes `-Dplatform-sdk-version=34`.", "label": "[doc]", "source": S("section 5")},
     src + "meson.options 607-614 (min 25, value 35); docs/android.rst line 89 '-Dplatform-sdk-version=34'; meson.build 1144 (-DANDROID_API_LEVEL from it). The staged line's 'android-strict defaults to true' (meson.options 38-45, true) is left out here: staged twins outside this list hold it (WJD22, WXD2), and WJD22 also holds the docs' 34; the session removes the duplicate.")
fold("WKD9", 12, "D", {"fact": "Mesa (pin `d6cc2dc2e4`) refuses `xmlconfig` on Android ('xmlconfig not available on Android or Windows', `meson.build`), so an Android Turnip reads no drirc file at run time: its per-engine defaults from `src/freedreno/vulkan/00-turnip-defaults.conf`, among them `tu_autotune_algorithm` `prefer_sysmem` for engines named DXVK or vkd3d, are compiled in.", "label": "[doc]", "source": S("section 5")},
     src + "meson.build 1961-1967 (use_xmlconfig .require(not android or windows)); meson.options 822-830 ('If disabled, the default driconf file is hardcoded into Mesa'); 00-turnip-defaults.conf line 21 (engine 'DXVK|vkd3d') and 44-48 (prefer_sysmem, 'DX games almost always tend to prefer SYSMEM over GMEM'); src/freedreno/vulkan/meson.build 20-28 (tu_drirc generated from it). The prefer_sysmem rule itself is chain D15.15; the new fact is that no file can change it on Android. Twins outside this list: WQD3, WTD32 (the autotune order).")
fold("WKD10", 12, "D", {"fact": "Mesa's `shader-cache-max-size` build option (pin `d6cc2dc2e4`) sets the default of `MESA_SHADER_CACHE_MAX_SIZE`; if unset, 'a maximum size of 1GB will be used' (`meson.options`).", "label": "[doc]", "source": S("section 5")},
     src + "meson.options 271-283 (value '', description ends 'if unset, a maximum size of 1GB will be used'). Twin outside this list: XPD11 (the variable's parsing and 1 GiB default, disk_cache.c).")
fold("WKD12", 12, "D", {"fact": "Much of Turnip at Mesa's pin (`d6cc2dc2e4`) is generated at build time and is not in the source tree: the per-generation entry-point tables (`tu_device_entrypoints_a8xx` among them, `--tmpl-variants <A6XX> <A7XX> <A8XX>`), the register packers, NIR opcodes, the drirc tables from `00-turnip-defaults.conf` and `shader_stats.h` from `src/util/shader_stats.xml`; a grep of the tree finds their uses, not their definitions.", "label": "[doc]", "source": S("section 6")},
     src + "src/freedreno/vulkan/meson.build 4-13 (tu_entrypoints custom_target, --tmpl-variants), 20-28 (tu_drirc from 00-turnip-defaults.conf); tu_device.cc 2922 uses tu_device_entrypoints_a8xx (no definition in the tree); src/util/meson.build 295 (shader_stats.xml input). Staged as 'report'; now read at the source.")
foldp("WKD15", 12, [
    dp("Turnip's CI jobs at Mesa's pin (`d6cc2dc2e4`, `src/freedreno/ci/gitlab-ci.yml`) run only on Adreno 618, 660, 702 and 750 boards (`a618-vk`, `a618-vk-asan`, `a618-android`, `a618-android-cts`, `a618-angle`, `a660-vk`, `a660-vk-full`, `a660-vk-traces-restricted`, `a660-angle`, `a702-vk`, `a750-vk`, `a750-angle`): no A8xx GPU.", S("section 7.3")),
    dp("Mesa's CI at the pin (`d6cc2dc2e4`) only compiles Turnip's KGSL back end, in the build-only `debian-no-libdrm` job (`VULKAN_DRIVERS: freedreno`, `BUILDTYPE: release`, `-D freedreno-kmds=kgsl`), and runs it on no device; CI's Android build `debian-android` uses `-D freedreno-kmds=msm,virtio` at `BUILDTYPE: debug`.", S("section 7.3"))],
    src + "src/freedreno/ci/gitlab-ci.yml (every job read: the turnip-rules jobs are the twelve named; no a8xx anywhere); .gitlab-ci/build/gitlab-ci.yml 599-608 (debian-no-libdrm extends .meson-build-only, freedreno, release, kgsl) and 362-396 (debian-android: BUILDTYPE debug, freedreno-kmds=msm,virtio). The staged list left out the three ANGLE-on-Turnip jobs (a618-angle, a660-angle, a750-angle, all .*-turnip-manual-rules); the source's full list is folded. Split in two. Twins outside this list: WJD14 (no A8xx board, no KGSL job) and WLD2 (no A8xx expectation files); D12.24's 'checked by CI' is Banners' own CI, not Mesa's.")
fold("WKD16", 12, "D", {"fact": "Mesa's A750 CI suite (`deqp-freedreno-a750-vk.toml` at the pin `d6cc2dc2e4`) runs dEQP again under the `TU_DEBUG` variants `gmem,forcebin,forcecb`, `gmem,unaligned_store`, `gmem`, `sysmem` and, for render-pass tests only, `dynamic`, adds a second-queue emulation run, and runs vkd3d-proton's own tests (`[[vkd3d]]`).", "label": "[doc]", "source": S("section 7.4")},
     src + "src/freedreno/ci/deqp-freedreno-a750-vk.toml lines 14-105 (prefixes gmem-, gmem-unaligned-, gmem-cb-, bypass-, dynamic-, multiq-; [[vkd3d]] prefix vkd3d-). The staged line left out the dynamic variant and the multiq run; the source's full list is folded. forcecb is a CI switch (D17.9; C12.7 keeps it off the phone).")
fold("WKD18", 12, "D", {"fact": "No Turnip CI job at Mesa's pin (`d6cc2dc2e4`) replays shader fossils (`src/freedreno/ci/` names none), so ir3 compiler changes for Turnip are not statistically checked in Mesa's CI; their authors quote their own numbers.", "label": "[doc]", "source": S("section 7.5")},
     src + "grep 'fossil' in src/freedreno/ci/: no hit (only src/amd/ci/gitlab-ci.yml has one); the authors' own numbers: report only (expert/mesa/01 section 7.5). Staged as 'report'; the fossil half now read at the source. The staged line's second fact (performance jobs never block a merge, .gitlab-ci/test-source-dep.yml 115-124 allow_failure: true, read and true) bears on no package on the phone and is left out.")
fold("WKD19", 12, "D", {"fact": "Every commit that lands on Mesa's `main` carries a `Part-of: <MR URL>` trailer that Marge, the merge bot, appends (`docs/submittingpatches.rst` at the pin `d6cc2dc2e4`; all 200 newest commits there carry one), so a Mesa commit names its merge request.", "label": "[doc]", "source": S("section 7.6")},
     src + "docs/submittingpatches.rst 420-447 (Marge, 'Part-of: which contains the URL back to the MR that merged the commit'); git log -n 200 at the pin: 200 of 200 messages have a Part-of line. Folded the Part-of half only: the staged line's farm switch (.ci-farms/ to .ci-farms-disabled/) is Mesa's CI housekeeping and bears on no phone fact.")
fold("WKD20", 12, "D", {"fact": "Mesa `main` is `27.0.0-devel` (`VERSION`); the release calendar at the pin (`d6cc2dc2e4`, `docs/release-calendar.csv`) has 26.3 as the only branch with releases, every two weeks from 26.3.2 (2 Dec 2026) to 26.3.8 (24 Feb 2027, 'the last planned release of the 26.3.x series'), and 27.0.0-rc1 on 13 Jan 2027.", "label": "[doc]", "source": S("section 9")},
     src + "VERSION '27.0.0-devel'; docs/release-calendar.csv (all 11 rows; unchanged in the 5 Dec clone a3951e61ed). Agrees with D12.13 and adds 26.3.8 as the last planned 26.3 release.",
     marks=[{"id": "D12.13", "how": "refined", "note": "the calendar's last planned 26.3 release, 26.3.8 on 24 Feb 2027"}])
held("WKD21", "D12.10", "src: the release tags ARE in the pinned clone (mesa-26.3.0 0a6fa60abb 9 Nov, mesa-26.3.1 fec8830e9c 18 Nov, mesa-26.2.8 36cc09f44f 25 Nov 2026), so the staged parenthetical 'the release tags are not in the pinned clone' is wrong. D12.10 holds 26.3.0 (9 Nov) and 26.3.1 (18 Nov); 26.2.8 is an older series no package or chain line uses.")
fold("WKD22", 12, "D", {"fact": "Mesa's pick script (`resolve_nomination()`, `bin/pick/core.py` at the pin `d6cc2dc2e4`) nominates a commit with a `Fixes:` trailer (6 to 40 hex digits, case-insensitive) only if the fixed commit is in the release branch, and then ignores any `Backport-to:` or `Cc:` in the same message; without `Fixes:`, `Backport-to:` (or the deprecated `Cc: mesa-stable`) nominates it.", "label": "[doc]", "source": S("section 9")},
     src + "bin/pick/core.py 51-55 (IS_FIX, IS_CC, IS_BACKPORT regexes), 292-337 (resolve_nomination: Fixes branch returns before Backport-to and Cc are read, nominated only if is_commit_in_branch). Staged text as is.")
held("WKD23", "WKD15", "the same fact as WKD15's two parts (no A8xx board, KGSL never executed); 'Mesa's own pitfall' is the report's pitfall P9, not Mesa's, and its advice to say how a change was tested adds no phone fact")
hold("WKD11", "out of scope: Meson's default driver list on an aarch64 Linux host (meson.build 274-282, read and true) bears on no package on the phone; the project builds no Turnip of its own (B12.5)")
hold("WKD13", "out of scope: how code lands on Mesa's main (Marge, manual pre-merge jobs, nightlies) bears on no phone fact; WKD19 keeps the one part the project uses (Part-of names the MR)")
hold("WKD14", "out of scope: which paths trigger Mesa's Turnip CI jobs and the hw_jobs input (gitlab-ci-inc.yml 6-9, 68-75, read and true) bear on no package on the phone; WKD15 holds what CI does not cover")
hold("WKD17", "out of scope: the semantics of Mesa CI's expectation files bear on no phone fact (twin WLD1 in expert-mesa-link12-02 says the same)")
hold("WKD24", "out of scope: Mesa's exemplar for updating expectation files in a fix bears on no phone fact")

# ---------- data: the stager's slice ----------
foldp("SBD46", 12, [
    dp("In a Mesa build without `NDEBUG` (`buildtype` debug, or debugoptimized, Mesa's default; pin `d6cc2dc2e4`) `NIR_PASS` runs `nir_validate_shader()` after every NIR pass that reports progress, unless `NIR_DEBUG=novalidate` is set; a release build compiles the validation out (`src/compiler/nir/nir.h`, `nir_validate.c`).",
       SB("4. The top-level build: defaults and what a build type turns on"))],
    src + "src/compiler/nir/nir.h 5384-5426 (#ifndef NDEBUG; the #else stub of nir_validate_shader does nothing), 5499-5525 (NIR_PASS calls nir_validate_shader after a pass that returns progress); nir_validate.c 2535-2538 (returns at once under NIR_DEBUG(NOVALIDATE)). The hand slice lacks it (WKD4 and WKD5 say what NDEBUG drops, not that debugoptimized validates every pass, which bears on a package built at Mesa's default). Judge: pass. Rewritten to stand alone (pin, the release side).")
H = {
 "SBD1": ("WKD1", "its Meson 1.7.0 is WKD1; Python 3.10 is a build-host prerequisite no phone fact uses (judge: one_fact fail)"),
 "SBD4": ("WKD1", "the defaults are WKD1, the assertion and MESA_DEBUG part WKD4's two parts; C11 and C++17 bear on nothing here (judge: one_fact fail)"),
 "SBD5": ("WKD12", "the code generated at build time; WKD12 read at the source (judge: one_fact fail)"),
 "SBD7": ("WKD15", "the CI boards and no A8xx: WKD15, read at the source with the full job list"),
 "SBD10": ("WKD22", "the stable trailers; WKD22 has the exact rule read in bin/pick/core.py"),
 "SBD16": ("WKD2", "VK_HEADER_VERSION 368 is WKD2's second part; the include/ map adds no phone fact (judge: one_fact fail)"),
 "SBD17": ("WKD2", "msm_kgsl.h, WKD2's first part"),
 "SBD42": ("WKD1", "Meson 1.7.0 and debugoptimized: WKD1 (-O2 -g adds nothing used here)"),
 "SBD43": ("WKD4", "b_ndebug=if-release and release builds without assertions: WKD4's first part"),
 "SBD44": ("WKD4", "MESA_DEBUG only for debug builds: WKD4's second part"),
 "SBD45": ("WKD6", "LTO refused unless allow-broken-lto: WKD6"),
 "SBD50": ("WKD3", "freedreno-kmds defaults to msm: WKD3's first part, read in meson.options; the no-msm consequences bear on no package here (judge: one_fact fail)"),
 "SBD54": ("WKD9", "xmlconfig refused on Android, defaults compiled in: WKD9"),
 "SBD55": ("WKD10", "1 GB default: WKD10"),
 "SBD56": ("WKD8", "platform-sdk-version default 35: WKD8"),
 "SBD57": ("WKD12", "the per-generation entry-point tables: WKD12 (judge: one_fact fail)"),
 "SBD58": ("WKD12", "code generated from vk.xml: WKD12's generated code (judge: one_fact fail)"),
 "SBD60": ("WKD12", "the register packers: WKD12 (judge: one_fact fail)"),
 "SBD61": ("WKD12", "a generated header: WKD12's generated code"),
 "SBD62": ("WKD12", "the generated ISA encoder and disassembler: WKD12's generated code"),
 "SBD83": ("WKD15", "the only Turnip GPUs in CI: WKD15's first part"),
 "SBD84": ("WKD15", "no A8xx job and no KGSL run: WKD15's two parts (judge: one_fact fail)"),
 "SBD86": ("WKD20", "27.0.0-devel: WKD20 (and D12.13)"),
 "SBD87": ("WKD20", "26.3.2 to 26.3.8: WKD20"),
 "SBD92": ("WKD22", "Fixes: needs the fixed commit in the branch, then other trailers are ignored: WKD22"),
 "SBD100": ("WKD22", "the Fixes: dependency on the branch: WKD22"),
 "SBD102": ("WKD4", "release sets NDEBUG through b_ndebug=if-release: WKD4"),
 "SBD103": ("WKD5", "NIR_DEBUG, NIR_SKIP and ir3 validators compiled out under NDEBUG: WKD5's first part"),
 "SBD104": ("WKD12", "generated names a grep does not find defined: WKD12"),
 "SBD110": ("WKD15", "no A750 coverage of the A830 and no KGSL job: WKD15 (judge: one_fact fail, chain cannot tell; WKD15 settles it at the source)"),
 "SBD112": ("WKD6", "LTO refused since cb571550cc6: WKD6; the 'bug reports not acted on' half is a code comment, meson.build 49-50"),
 "SBD129": ("WKD22", "what a nomination is: WKD22's rule"),
}
OOS = "out of scope: bears on no package on the phone or chain line"
R = {
 "SBD2": "out of scope: build-host Python modules (judge: one_fact fail)",
 "SBD3": "out of scope: build-host tools; its 'no LLVM' half is WKD1 (judge: one_fact fail)",
 "SBD6": "out of scope: how Mesa's CI includes jobs and merges (WKD13 held back for the same reason; judge: one_fact fail)",
 "SBD8": "out of scope: expectation-file practice (WKD17, WKD24 held back for the same reason)",
 "SBD9": "out of scope: Mesa's general release cadence; WKD20 holds the calendar the chain uses",
 "SBD11": OOS + " (a map of Mesa's tree)", "SBD12": OOS + " (a map of Mesa's tree)", "SBD13": OOS + " (a map of Mesa's tree)",
 "SBD14": OOS + " (a map of Mesa's tree)", "SBD15": OOS + " (a map of Mesa's tree)",
 "SBD18": OOS + " (a map of Mesa's tree; WXD2 in expert-mesa-link12-14 holds what -Dandroid-stub=true changes)",
 "SBD19": OOS + " (a map of Mesa's tree)", "SBD20": OOS + " (a map of Mesa's tree)", "SBD21": OOS + " (a map of Mesa's tree)",
 "SBD22": OOS + ": the AOSP build is not how any candidate package is made (judge: one_fact fail)",
 "SBD23": OOS + " (a map of Mesa's tree; judge: one_fact and faithful fail)",
 "SBD24": OOS + " (a map of Mesa's tree)",
 "SBD25": OOS + ": Mesa's CI farm switch (left out of WKD19 for the same reason)",
 "SBD26": OOS + " (a map of Mesa's tree; judge: one_fact fail)", "SBD27": OOS + " (a map of Mesa's tree)",
 "SBD28": OOS + ": build order inside src/freedreno (judge: one_fact fail)",
 "SBD29": OOS + ": build conditions of tool directories (judge: one_fact fail)",
 "SBD30": OOS + ": where register XML lives (judge: one_fact fail)",
 "SBD31": OOS + " (a map of src/freedreno; judge: one_fact fail)", "SBD32": OOS + " (a map of src/freedreno; judge: one_fact fail)",
 "SBD33": OOS + " (a map of src/freedreno; judge: one_fact fail)", "SBD34": OOS + " (a map of src/freedreno; judge: one_fact fail)",
 "SBD35": OOS + " (a map of src/freedreno; judge: one_fact fail)", "SBD36": OOS + " (a map of src/freedreno; judge: one_fact fail)",
 "SBD37": OOS + " (a map of src/freedreno; judge: one_fact fail)", "SBD38": OOS + " (a map of src/freedreno)",
 "SBD39": OOS + " (a map of src/freedreno)", "SBD40": OOS + " (a map of src/freedreno)", "SBD41": OOS + ": what Turnip links",
 "SBD47": OOS + ": the mirror build layout",
 "SBD48": OOS + ": Meson's default driver list on an aarch64 Linux host (WKD11 held back for the same reason)",
 "SBD49": OOS + ": an empty Gallium list (judge: chain cannot tell)",
 "SBD51": OOS + ": the default window-system platforms (judge: one_fact fail)",
 "SBD52": OOS + ": sanitizer builds (judge: one_fact fail)",
 "SBD53": OOS + ": the shader-cache build feature; the run-time default on Android is WTD21's (expert-mesa-link12-10) (judge: one_fact fail)",
 "SBD59": OOS + ": the ICD manifest's API version; the phone's packages are loaded by adrenotools, not through a manifest (judge: one_fact fail)",
 "SBD63": OOS + ": Mesa's CI stage order", "SBD64": OOS + ": a CI run limit",
 "SBD65": OOS + ": Mesa's pipeline kinds (WKD13 held back for the same reason; judge: one_fact fail)",
 "SBD66": OOS + ": Mesa's pipeline kinds (judge: one_fact fail)", "SBD67": OOS + ": the nightly CI time",
 "SBD68": OOS + ": Mesa's pipeline kinds", "SBD69": OOS + ": Mesa's pipeline kinds",
 "SBD70": OOS + ": CI trigger paths (WKD14 held back for the same reason)", "SBD71": OOS + ": CI trigger paths (WKD14)",
 "SBD72": OOS + ": CI trigger paths (WKD14)", "SBD73": OOS + ": CI trigger paths (WKD14)", "SBD74": OOS + ": CI trigger paths (WKD14)",
 "SBD75": "wrong as written: it calls 2b0901be020, the commit that added hw_jobs (authored 10 Mar, committed 30 Jun 2026), 'the pin'; Mesa's pin is d6cc2dc2e4 (chain-inbox/README.md says so too); and CI trigger inputs bear on no phone fact (judge: one_fact fail)",
 "SBD76": OOS + ": a CI pipeline input",
 "SBD77": OOS + ": CI board parallelism (judge: one_fact fail)", "SBD78": OOS + ": CI timeouts (judge: one_fact fail)",
 "SBD79": OOS + ": CI board parallelism", "SBD80": OOS + ": CI board parallelism (judge: one_fact fail)",
 "SBD81": OOS + ": the A702 board's farm; WKD15 lists a702-vk", "SBD82": OOS + ": a CI driver-name variable",
 "SBD85": "records no fact: the report's Linux build command was never configured (the hand slice: 'nothing new')",
 "SBD88": "wrong at its source: the calendar's 3 Feb 2027 row is '27.0.0-rc4 ... Or 27.0.0 final' (docs/release-calendar.csv at d6cc2dc2e4), not a fourth candidate for certain; D12.13 has the final about 3 Feb (judge: faithful and chain fail)",
 "SBD89": OOS + ": Mesa's general release cadence (judge: one_fact fail)",
 "SBD90": OOS + ": the general bug-fix rule; WKD20 has the calendar the chain uses",
 "SBD91": OOS + ": who pushes to release branches (judge: one_fact fail)",
 "SBD93": OOS + ": the version scope of Backport-to (bin/pick/core.py 321-332, read and true) is used by no chain line; WKD22 holds the rule L12.3 needs (judge: one_fact fail)",
 "SBD94": OOS + ": the stable branch's acceptance criteria (judge: one_fact fail)",
 "SBD95": OOS + ": build-order invariant (judge: one_fact fail)", "SBD96": OOS + ": XML include rule",
 "SBD97": OOS + ": the Linux export list; the Android half (only HMI) is WJD26 in expert-mesa-link11-02",
 "SBD98": OOS + ": the CI baseline (WKD17 held back for the same reason)",
 "SBD99": OOS + ": Marge tests only a series' tip (the hand slice: I5 bears on no phone fact)",
 "SBD101": OOS + ": Meson's default drivers on an arm64 Linux host (WKD11 held back for the same reason; judge: one_fact fail)",
 "SBD105": OOS + ": an include rule for Mesa developers",
 "SBD106": OOS + ": CI's warning flags and compilers (left out of WKD7 for the same reason; judge: one_fact fail)",
 "SBD107": OOS + ": a compiler warning setting", "SBD108": OOS + ": CI expectation files (WKD17 held back for the same reason)",
 "SBD109": OOS + ": a CI suite variable",
 "SBD111": "wrong as written: 'Backport-to: is not read by resolve_nomination()' is false, the pinned bin/pick/core.py 321-332 reads it whenever the message has no Fixes:; WKD22 has the rule right (judge: one_fact fail)",
 "SBD113": OOS + ": register XML validation", "SBD114": OOS + ": Mesa's commit-prefix habit",
 "SBD115": "records no fact (the report's 'How to check' holds commands only; judge: faithful cannot tell)",
 "SBD116": OOS + ": a generator rework for Mesa developers (judge: one_fact fail)",
 "SBD117": OOS + ": CI job history", "SBD118": OOS + ": CI flake reporting", "SBD119": OOS + ": CI concurrency",
 "SBD120": OOS + ": AMD build options",
 "SBD121": OOS + " (a glossary entry)", "SBD122": OOS + " (a glossary entry; WKD19 holds the Part-of trailer)",
 "SBD123": OOS + " (a glossary entry; WLD1 in expert-mesa-link12-02 holds it)", "SBD124": OOS + " (a glossary entry; WLD1)",
 "SBD125": OOS + " (a glossary entry; WLD1)", "SBD126": OOS + " (a glossary entry)", "SBD127": OOS + " (a glossary entry)",
 "SBD128": OOS + " (a glossary entry)", "SBD130": OOS + " (a glossary entry)",
}
for i in range(1, 131):
    sid = f"SBD{i}"
    if sid == "SBD46": continue
    if sid in H:
        same, why = H[sid]
        held(sid, same, "report and pinned tree: " + why)
    elif sid in R:
        hold(sid, R[sid])
    else:
        raise SystemExit("missing " + sid)

# ---------- logic ----------
fold("WKL1", 12, "L", {"from": "WKD8, WJD20, WJD21", "therefore": "A strict Turnip package built at Meson's default Android level (35) keeps `maintenance5`, `maintenance6` and `load_store_op_none` visible, so current DXVK does not refuse it for those three; only a build below 35 (such as Mesa's documented example, 34) or a build that names their absence otherwise hides them, so for each candidate package (V30, V38, a Banners-AIO, R3) the question is its recipe's `platform-sdk-version` and `android-strict` [inferred]."},
     "follows from WKD8 (default 35, docs example 34) and WJD20 (the three at level 35; allow list keyed on ANDROID_API_LEVEL, meson.build 1144, vk_extensions.py 106-115, read at the pin) and WJD21 (DXVK's required extensions). Staged text softened: 'can run current DXVK' became 'is not refused for those three' (DXVK needs more than these, D14.2); the staged IDs WJL3 and WJO1 it narrowed are no longer named in the cell, so it does not wait on them.")
fold("WKL2", 12, "L", {"from": "WKD9, D15.15", "therefore": "On the phone no file can change the drirc choices of a Turnip package built for the Android platform: every DXVK and VKD3D-Proton game starts with `prefer_sysmem` from the compiled-in table, and only environment variables set in the container (`TU_AUTOTUNE_ALGO`, read before drirc upstream and unchecked in V30, D15.15; `TU_DEBUG`) override it [inferred]."},
     "follows from WKD9 (xmlconfig refused on Android) and D15.15 (the rule, its order upstream, V30 unchecked). Staged text kept, with D15.15's caveat on V30 added.")
fold("WKL3", 17, "L", {"from": "WKD10, S17.20, D16.16", "therefore": "S17.20's `MESA_SHADER_CACHE_MAX_SIZE=1G` equals Mesa's own default for a package built without `shader-cache-max-size`; its effect is to undo GameNative's container default of 512 MB (D16.16), not to enlarge the cache beyond Mesa's default [inferred]."},
     "follows from WKD10 (1 GB when unset), S17.20 and D16.16 (GameNative caps Mesa's cache at 512 MB; Container.java DEFAULT_ENV_VARS 'MESA_SHADER_CACHE_MAX_SIZE=512MB' in the 5 Dec GameNative clone). The staged cell cited research/adreno-830/notes/custom-drivers.md; D16.16 is the chain line for it.",
     marks=[{"id": "S17.20", "how": "refined", "note": "1G only restores Mesa's own default over GameNative's 512 MB"}])
fold("WKL4", 12, "L", {"from": "WKD22, WJD10, WJD12", "therefore": "The pick rule explains the release gaps: `5b2db4b8e3e` names `f448ad3adf7`, which is in `26.3-branchpoint`, so it was nominated and reached 26.3.0 (as `25248e6de63`); `df911094d36` and `cc656a6ce1e` carry no trailer and are never nominated, so they reach 26.3.x only through a hand backport merge request, as L12.3 says for the others [inferred]."},
     "checked at the pin: git merge-base --is-ancestor f448ad3adf7 26.3-branchpoint (yes); 5b2db4b8e3e's message has 'Fixes: f448ad3adf7' and is not in the branch point; its pick 25248e6de63 is an ancestor of the mesa-26.3.0 tag (tags are in the pinned clone); df911094d36 and cc656a6ce1e carry only Part-of (MR 46114), are not in the branch point, and their subjects are not in 26.3-branchpoint..mesa-26.3.1.")
fold("WKL5", 12, "L", {"from": "WKD15, D12.24", "therefore": "No CI result says how a Turnip package behaves on the Adreno 830 under KGSL: Mesa's CI runs no A8xx board and never executes the KGSL back end, and Banners' 'checked by CI' is a build check, not a device test; so the phone's own probe (O12.1) is the first test of any package on this phone [inferred]."},
     "follows from WKD15 and D12.24. Rewritten from the staged text: it named WKD23 (held as WKD15), and 'a package's CI passed' conflated Mesa's CI with Banners' own; 'the first real test' became 'the first test on this phone', as D12.24 says AIO was tested on another Adreno 830.")

with open(OUT, "w") as f:
    for d in D:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
print(len(D))
