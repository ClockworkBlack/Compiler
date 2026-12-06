import json
OUT="/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-15.jsonl"
S={}
# sources, as staged
S['dol06_34']="[expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.4"
S['dol06_43']="[expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.3"
S['dolR']="[expert/dolphin/README](../../expert/dolphin/README.md), \"By symptom on the phone\""
S['dx03']="[expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), \"Pitfalls\""
S['dx11']="[expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 9"
S['dxR']="[expert/dxvk/README](../../expert/dxvk/README.md), \"By symptom on the phone\""
S['e01_4']="[expert/01](../../expert/01-stack-on-the-fold7.md), section 4"
S['e01_6']="[expert/01](../../expert/01-stack-on-the-fold7.md), section 6"
S['e01_8']="[expert/01](../../expert/01-stack-on-the-fold7.md), section 8"
S['m01T']="[expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), \"Terms\""
def m02(s): return f"[expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section {s}"
def m03(s): return f"[expert/mesa/03](../../expert/mesa/03-nir.md), {s}"
def m04(s): return f"[expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), {s}"
def m05(s): return f"[expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), {s}"
MP="mesa@d6cc2dc2e495"
V30B="Mesa main of 25 Apr 2026 (642bed9eba, the newer clone), V30's base"
D=[]
def fold(sid, link, kind, cells, checked, marks=None):
    d={"staged":sid,"action":"fold","link":link,"kind":kind,"cells":cells,"checked":checked}
    if marks: d["marks"]=marks
    D.append(d)
def held(sid, same, checked): D.append({"staged":sid,"action":"held","same_as":same,"checked":checked})
def hold(sid, reason): D.append({"staged":sid,"action":"hold","reason":reason})
OOS="out of scope: Mesa's contribution process or compiler internals for driver developers, with no consequence for running the games on this phone; the project builds and submits no Turnip of its own (B12.5 rejected)"

# ---------------- DATA ----------------
# Dolphin slice
held("QLD1","D19.13","src: dolphin@44f6a703cbf2 Source/Core/VideoBackends/Vulkan/VulkanContext.cpp lines 932-1025 (DriverIsMesa, GetMesaDriver, the 0x5143/'Adreno' branch): correct; D19.13 already holds the outcome (Turnip classed as Mesa/freedreno)")
fold("QLD2",19,"D",{"fact":"Dolphin (pin 44f6a703cbf2) reads a device's `driverID` only when the device reports Vulkan 1.2 or later: the `PhysicalDeviceInfo` constructor chains `VkPhysicalDeviceVulkan12Properties` only then, and `InitDriverDetails()` notes 'driver_id may be 0 on vulkan < 1.2' (`VulkanContext.cpp`). A Turnip reporting Vulkan 1.1 would have `driverID` 0, fall through to vendor 0x5143 and be classed as Qualcomm's driver, with Qualcomm's work-arounds.","label":"[doc]; [inferred] (a Turnip reporting 1.1)","source":S['dol06_34']},
     "src: dolphin@44f6a703cbf2 Source/Core/VideoBackends/Vulkan/VulkanContext.cpp lines 40-60 and 977-1025; the consequence is the note's own inference, labelled so")
held("QLD3","D19.2","src: dolphin@44f6a703cbf2: 003c61b78b 'Vulkan: Fetch driverVersion' authored 16 Aug 2026, merged with 4ba37f1dde in eb236466c4 (4 Oct 2026), all correct; D19.2 (2609b first with 'Vulkan: Fetch driverVersion') and D19.3 already hold the fact")
held("QLD4","D19.14","report only: expert/dolphin/06 section 4.3 (an inference from the table); D19.14 (the five Qualcomm Vulkan rows), D19.4 (the TEV gate covering 0x80320027) and D19.18 (one precompile thread on Android) already hold it")
fold("QLD5",19,"D",{"fact":"On Turnip, Dolphin (pin 44f6a703cbf2) applies only the Android precompile row of its Vulkan bug table: `Source/Core/VideoCommon/DriverDetails.cpp` has no `DRIVER_FREEDRENO` row, so the EFB depth buffer is D32F, reversed depth range and primitive restart are used, staging memory follows VMA's defaults, readbacks copy straight from the optimal image, and the TEV colour work-around is off.","label":"[doc]; [inferred] (what each missing row changes, read from the table)","source":S['dol06_43']},
     "src: dolphin@44f6a703cbf2 Source/Core/VideoCommon/DriverDetails.cpp lines 115-167: six DRIVER_QUALCOMM Vulkan rows (D32F clear, reversed depth range, slow cached readback, primitive restart, Android image-to-buffer copy, Android TEV colour zero from 0x802bc000), no DRIVER_FREEDRENO row, the precompile row for every Android driver; the note marks the consequences [inferred from the table]",
     [{"id":"D19.13","how":"refined","note":"what each of Dolphin's missing Qualcomm rows changes on Turnip"}])
fold("QLD6",19,"D",{"fact":"Dolphin's `EmulationActivity` (pin 44f6a703cbf2, `Source/Android/app/src/main/AndroidManifest.xml`) declares no `android:configChanges` (the settings activity declares `orientation|screenSize`), so folding or unfolding the Fold 7 recreates the game screen while emulation keeps running; it declares `android:preferMinimalPostProcessing=\"true\"`.","label":"[doc]; [inferred] (the recreation, from the manifest)","source":S['dolR']},
     "src: dolphin@44f6a703cbf2 Source/Android/app/src/main/AndroidManifest.xml lines 82-99; the README row and expert/dolphin/07 (line 25 and 144) give the recreation, the latter marked [inferred from the manifest]")
hold("QLD7","a reading guide to the expert notes' files, not a fact: no figure, setting or behaviour to fold (an M line is the session's to add if wanted)")
fold("QDD14",19,"D",{"fact":"Dolphin (pin 44f6a703cbf2) on Android loads a custom driver only when GFX `DriverLibName` is set and `SupportsCustomDriver()` holds (`android_get_device_api_level() >= 28`), through `adrenotools_open_libvulkan()` with `ADRENOTOOLS_DRIVER_FILE_REDIRECT | ADRENOTOOLS_DRIVER_CUSTOM`. If that load fails it logs 'Loading driver {} failed.' and goes on with the system driver, logging 'Loading system driver' (`Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp`, log category HOST_GPU).","label":"[doc]","source":S['e01_6']},
     "src: dolphin@44f6a703cbf2 Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp lines 60-84 and 250-253",
     [{"id":"D19.10","how":"refined","note":"a failed custom driver falls back to the system driver, seen only in the log"}])
# DXVK slice
fold("VCD1",12,"D",{"fact":"Turnip does not implement `VK_EXT_memory_priority`: no file under `src/freedreno/vulkan/` names `memory_priority` at Mesa's pin (d6cc2dc2e495, 3 Dec 2026) or in Mesa main of 5 Dec 2026. So DXVK's memory priorities, and its fix of the 0.0 priority for host-visible VRAM (`29dd21b3`, first in 3.2), do not reach the phone on Turnip.","label":"[doc]","source":S['dx03']},
     "src: grep of mesa@d6cc2dc2e495 and the 5 Dec clone (a3951e61ed) src/freedreno/vulkan/: no match; dxvk@736e80bedeb4: 29dd21b3 (21 Oct 2026) first in tag v3.2")
held("VCD2","D14.14","src: dxvk@736e80bedeb4 src/dxvk/dxvk_memory.cpp line 793 (enforceBudget only on a discrete GPU without unified memory); D14.14 already holds that DXVK enforces no budget on a phone and that dxvk.maxMemoryBudget is a debug cap")
fold("VCD3",14,"D",{"fact":"When DXVK (pin 736e80bedeb4) cannot allocate a sampler it logs 'Failed to allocate sampler, using default one.' at error level and draws with the default sampler (`src/dxvk/dxvk_sampler.cpp`): a log line that explains wrong texture filtering.","label":"[doc]","source":S['dx03']},
     "src: dxvk@736e80bedeb4 src/dxvk/dxvk_sampler.cpp line 558 (Logger::err)")
hold("VCD4","out of scope: DXVK's Direct3D 9 float emulation; no game of this project runs on Direct3D 9 (GTA V uses Direct3D 11 and 12, NFL Street runs in Dolphin). Verified correct at dxvk@736e80bedeb4 src/d3d9/d3d9_options.cpp lines 90-104 and at v2.4.1")
hold("VCD5","out of scope: what Turnip's integrated device type does to DXVK's Direct3D 9 constant buffers; no game of this project runs on Direct3D 9")
hold("VCD6","out of scope: DXVK's Direct3D 9 ProcessVertices path; no game of this project runs on Direct3D 9")
fold("VCD7",14,"D",{"fact":"DXVK's ARM64 path by release: ARM64EC builds since v2.3.1 (`0776d764`, 9 Mar 2024; the tag of 20 Mar 2024); on ARM64EC its hot-patchable entry points carry `hybrid_patchable` since 3.1 (`8c4fd272`, 20 Aug 2026) and the DXGI swap-chain dispatcher's methods since 3.2 (`c6f453f7`, 16 Nov 2026, for games that hook them on ARM64EC Proton); the ARM64X cross file and CI build since 3.2 (`7dd5edc1`, `0f5c295c`, 17 Sep 2026).","label":"[doc]","source":S['dx11']},
     "src: dxvk@736e80bedeb4 git log and tag --contains for each commit. Corrected: the staged '0776d764, 20 Mar 2024' is the tag's date; the commit is of 9 Mar 2024. c6f453f7's message: marked hotpatchable 'so the game works on arm64ec proton'. Agrees with D14.29 (partly replaced, D2.34, D14.42) and adds the hot-patch marks")
fold("VCD8",14,"D",{"fact":"Since DXVK 3.0 (`ec9111c0`, 'Potential tiler optimization … Needs maintenance10 to not regress performance') image copies inside a render pass may be drawn with input attachments, but only when the device has `dynamicRenderingLocalRead` and `maintenance10` (`src/dxvk/dxvk_context.cpp`, pin 736e80bedeb4). Turnip has no `maintenance10` at Mesa's pin (d6cc2dc2e495) or in Mesa main of 5 Dec 2026, so on Turnip DXVK 3.x keeps the ordinary copy.","label":"[doc]","source":S['dx11']},
     "src: dxvk@736e80bedeb4 src/dxvk/dxvk_context.cpp lines 4810-4813, ec9111c0's message, first in v3.0; mesa@d6cc2dc2e495 and the 5 Dec clone: no maintenance10 under src/freedreno/vulkan/")
fold("VCD9",14,"D",{"fact":"DXVK `02e2028c` (21 Oct 2026, first in 3.2) makes DXGI's QueryVideoMemoryInfo report the device-local budget for the non-local segment too on unified-memory devices, because Unreal Engine treats a missing non-local heap as a very old Intel GPU and switches effects off. Before it (2.4.1 to 3.1.1) the non-local segment counts only heaps that are not device-local, which a phone's driver does not have, so it reads 0.","label":"[doc]; [inferred] (0 on a phone before 3.2)","source":S['dx11']},
     "src: dxvk@736e80bedeb4 git show 02e2028c (src/dxgi/dxgi_adapter.cpp), first in v3.2")
hold("VCD10","too thin to fold: only the titles of DXVK issues #5899 and #6022 were read (report only, expert/dxvk/11 section 9); no driver version, device or fault is named")
fold("VCD11",12,"D",{"fact":"DXVK has required `maintenance5` since 2.7 (`5fa2adc9`) and `maintenance6` since 3.0 (`9ca8f647`); 2.4.1 enables `maintenance5` only when present. Mesa's Android-strict build, on by default (`android-strict` in `meson.options`), allows both extensions only when `ANDROID_API_LEVEL >= 35` (`src/vulkan/util/vk_extensions.py`, pin d6cc2dc2e495), so a Turnip built strict for API level 34 or lower hides them and DXVK 2.7 and later refuse the device.","label":"[doc]","source":S['dxR']},
     "src: dxvk@736e80bedeb4 src/dxvk/dxvk_device_info.cpp lines 1073-1074 (required), 5fa2adc9 first in v2.7, 9ca8f647 first in v3.0, v2.4.1 dxvk_adapter.cpp lines 406-408 (optional); mesa@d6cc2dc2e495 meson.options lines 39-45 (default true), src/vulkan/util/vk_extensions.py lines 106-115 and 358-359")
hold("VCD12","out of scope: DXVK's Direct3D 9 vendor masking; no game of this project runs on Direct3D 9. Verified: d121ec5d first in v2.7")
# expert-link12 slice
fold("QDD1",13,"D",{"fact":"FEX (pin efe2bb7c6373) reads its configuration once per process, at start: the ARM64EC module's `ProcessInit()` calls `FEX::Config::LoadConfig(AppConfigName, _environ, …)` with `AppConfigName` the executable's base name (`Source/Windows/ARM64EC/Module.cpp`), and the WOW64 module's `BTCpuProcessInit()` does the same (`Source/Windows/WOW64/Module.cpp`). A FEX variable that is not in a process's environment when it starts does not reach FEX in that process.","label":"[doc]","source":S['e01_4']},
     "src: fex@efe2bb7c6373 Source/Windows/ARM64EC/Module.cpp lines 740-749, Source/Windows/WOW64/Module.cpp lines 615-620")
fold("QDD2",13,"D",{"fact":"FEX (pin efe2bb7c6373) reads each option from an environment variable named `FEX_` plus the option's name in upper case: `Source/Common/Config.cpp` calls `GetVar(EnvMap, \"FEX_\" #enum)` for every option of the generated `ConfigValues.inl`, so `TSOEnabled` is read as `FEX_TSOENABLED`.","label":"[doc]","source":S['e01_4']},
     "src: fex@efe2bb7c6373 Source/Common/Config.cpp lines 337-345; TSOEnabled in FEXCore/Source/Interface/Config/Config.json.in line 607 (the enum is generated upper case)")
held("QDD3","D17.17","src: dxvk@736e80bedeb4 src/util/config/config.cpp lines 1744-1788 (file, then DXVK_CONFIG); D17.17 (DXVK_CONFIG the strongest source, split on ';') and D14.32 ('Found config env:') already hold it")
held("QDD4","D14.30","src: dxvk@736e80bedeb4 (getUserConfig then merge of the app profile); D14.30 already holds that a user's dxvk.conf or DXVK_CONFIG beats a built-in profile")
held("QDD5","D12.42","src: mesa@d6cc2dc2e495 src/freedreno/vulkan/tu_util.cc lines 129-160; D12.42 holds TU_DEBUG and TU_DEBUG_FILE; WOD16 (folded here) holds what TU_DEBUG_FILE can change")
held("QDD6","WOD10","the same xmlconfig.c override (environment beats conf, 'ATTENTION: option value of option %s ignored.'), staged twice; WOD10 folded here")
fold("QDD7",12,"D",{"fact":"On Android, Mesa (pin d6cc2dc2e495, `src/util/os_misc.c`) reads a system property only when the variable is unset: `os_get_option()` falls back to `os_get_android_option()`, which lower-cases the name, turns `_` into `.`, prefixes `mesa.` unless the name starts with `MESA_`, and tries `debug.<key>`, then `vendor.<key>`, and the bare key only in a build for Android API level below 33 (the level Mesa was built for, not the phone's). So `TU_DEBUG` is read from `debug.mesa.tu.debug`.","label":"[doc]","source":S['e01_4']},
     "src: mesa@d6cc2dc2e495 src/util/os_misc.c lines 182-219 and 253. Twin: WOD15 (held as this line)",
     [{"id":"D12.42","how":"refined","note":"the property's exact name and when Mesa reads it"}])
fold("QDD8",12,"D",{"fact":"Mesa builds that property name in buffers of `PROP_NAME_MAX` bytes (`key` and `full_key` in `os_get_android_option()`, pin d6cc2dc2e495), so a long name is cut short: with bionic's PROP_NAME_MAX of 32 a key over 31 characters, such as `debug.mesa.tu.autotune.algorithm` (32) or `debug.mesa.tu.override.uncached.as.cache.coherent` (49), is looked up truncated. Whether `adb shell setprop debug.mesa.…` works without root on the Fold 7 is untested.","label":"[doc] (Mesa's code); [inferred] (bionic's 32 bytes and the truncated lookup)","source":S['e01_4']},
     "src: mesa@d6cc2dc2e495 src/util/os_misc.c lines 185-213 (strlcpy/strlcat into PROP_NAME_MAX buffers). The two example lengths are counted here; bionic's PROP_NAME_MAX is not in a local tree, so it stays [inferred] as the staged line had it")
held("QDD9","WOD2","src: mesa@d6cc2dc2e495 src/freedreno/common/freedreno_devices.py lines 1569-1588 (the same A830 entry); WOD2 folded here holds it with the wildcard ids")
held("QDD10","D14.3","src: mesa@d6cc2dc2e495 tu_device.cc lines 139 and 1332 (1.4 on chip >= 7); D14.3 already holds that Turnip's builds report Vulkan 1.4 while the probe saw 1.3.284 through GameNative's Wrapper")
held("QDD11","D11.47","repo: kit/wine/results/2026-12-02-d3d12-probe-1.txt line 37; the slice itself lists it as held (D11.47, D14.15)")
held("QDD12","D14.5","src: dxvk@736e80bedeb4; D14.5 already holds DXVK's tiler mode by driver and its two hints; the longer driver list adds nothing for this phone")
held("QDD13","D19.14","src: dolphin@44f6a703cbf2 DriverDetails.cpp lines 115-167; D19.13, D19.14, D19.4 and D19.18 already hold the mapping, the Qualcomm rows, the TEV gate and the Android precompile row. Note: the staged text reads as if the image-copy row were gated at 0x802bc000; only the TEV row is")
fold("QDD15",12,"D",{"fact":"Turnip's `noconform` flag was removed by Mesa commit `82b868960e` ('tu: Enable VK_KHR_multiview and Vulkan 1.3 on all a6xx devices'), authored 10 Apr 2026 but committed 23 Sep 2026: it is in Mesa 26.3.0 and not in 26.2.0. So V30 (Mesa main of 25 Apr 2026) still parses `noconform`, and a Turnip without the flag ignores it silently: `parse_debug_string()` (`src/util/u_debug.c`) skips unknown names without a warning.","label":"[doc]","source":S['e01_8']+" (gives only the 10 Apr date)"},
     "src: mesa@d6cc2dc2e495 git log (author 2026-04-10, commit 2026-09-23), src/util/u_debug.c lines 449-472; the 5 Dec clone: ancestor of mesa-26.3.0, not of mesa-26.2.0",
     [{"id":"L12.14","how":"refined","note":"the removal's commit and dates; V30 still parses noconform"}])
held("QDD16","WOD16","src: mesa@d6cc2dc2e495 tu_util.cc lines 50-57 (nolrz is a runtime flag); WOD16 folded here holds the full list")
held("QDD17","WOD16","src: mesa@d6cc2dc2e495 tu_util.cc lines 143-149 (the warning); WOD16 folded here holds the rule and the warning")
# ---- Mesa 02 slice (WL)
hold("WLD1",OOS+" (Mesa CI expectation files)")
fold("WLD2",12,"D",{"fact":"At Mesa's pin (d6cc2dc2e495, 3 Dec 2026) `src/freedreno/ci/` holds dEQP configurations and expectation files for the Adreno 200, 306, 420, 530, 618, 660, 702 and 750 and none for any Adreno 8xx, and `src/freedreno/ci/gitlab-ci.yml` names no A8xx device: Mesa's CI does not run the Fold 7's GPU.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 ls src/freedreno/ci/ (deqp-freedreno-a200 … a750 and freedreno-a*-fails/flakes/skips files; no a8xx file) and grep of gitlab-ci.yml (Android jobs only on an a618)")
hold("WLD3",OOS+" (merge requests; a report from the owner goes to Mesa's issue tracker, WLD26)")
hold("WLD4",OOS+" (how Marge merges)")
fold("WLD5",12,"D",{"fact":"Mesa's `AGENTS.md` at the pin (d6cc2dc2e495): an AI must not create merge requests or post comments on Mesa's GitLab; commits an AI wrote carry exactly `Generated-by: LLM`, commits it helped with `Assisted-by: LLM`, with no model name since `cd876c445d8` ('docs: prohibit advertising the model', merged 22 Oct 2026).","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 AGENTS.md lines 1-9; cd876c445d8 committed 2026-10-22")
for x in ["WLD6","WLD7","WLD8"]: hold(x,OOS+" (formatting and licence form of a Mesa patch)")
hold("WLD9",OOS+" (Turnip's C++ build flags, for a self-built Turnip; B12.5, its only consumer, is rejected)")
hold("WLD10",OOS+" (Turnip's template code layout)")
hold("WLD11",OOS+" (a GCC 11 build fix for self-builders)")
hold("WLD12",OOS+" (commit-subject statistics)")
hold("WLD13",OOS+" (commit-message rules)")
hold("WLD14",OOS+" (Part-of and Signed-off-by trailers)")
fold("WLD15",12,"D",{"fact":"Mesa's stable-release picker (`bin/pick/core.py`, pin d6cc2dc2e495) nominates a commit for a stable branch from `Fixes: <6–40 hex digits>` (case-insensitive), `Backport-to: YY.N` or `Backport-to: *`, or the older `Cc: mesa-stable`, which `docs/submittingpatches.rst` stopped documenting with `b04ce90cac2` (merged 27 Nov 2026) and the picker still reads. `Fixes: #N` for an issue nominates nothing.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 bin/pick/core.py lines 51-55 (IS_FIX, IS_CC, IS_BACKPORT regexes) and 303-334; b04ce90cac2 committed 2026-11-27",
     [{"id":"L12.3","how":"refined","note":"which trailers nominate a fix for 26.3.x"}])
hold("WLD16",OOS+" (trailer counts, report only)")
hold("WLD17",OOS+" (shader statistics in ir3 commit messages)")
hold("WLD18",OOS+" (MR pipeline rules)")
hold("WLD19",OOS+" (what Mesa reviewers expect of a performance change); C12.12 already makes no speed claim")
fold("WLD20",12,"D",{"fact":"Mesa made Turnip's concurrent binning opt-in, through drirc `tu_allow_concurrent_binning`, with `5529f15f31b` ('tu: Disable concurrent binning by default due to perf regressions', authored 6 May, merged 14 May 2026): binning on the BV pipe has fewer vertex-fetch resources and was much slower in desktop games, with no case known where it helps. V30's base, Mesa main of 25 Apr 2026, predates it.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 git log -1 5529f15f31b (dates and message, which names the tu_allow_concurrent_binning toggle)",
     [{"id":"D12.20","how":"refined","note":"the commit and its date, after V30's base"}])
fold("WLD21",12,"D",{"fact":"Turnip's per-game workarounds are drirc options, off by default, that `src/freedreno/vulkan/00-turnip-defaults.conf` turns on by application or engine name. At Mesa's pin (d6cc2dc2e495) it holds 15 application entries (Red Dead Redemption 2, Metal Gear Solid 4, Uncharted 4, Half-Life: Alyx and others) and none for GTA V; its DXVK and vkd3d engine entries apply to every Direct3D game run through them.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 src/freedreno/vulkan/00-turnip-defaults.conf: 15 <application> entries, no GTA or Grand Theft match")
hold("WLD22",OOS+" (CODEOWNERS)")
fold("WLD23",12,"D",{"fact":"Mesa's `docs/submittingpatches.rst` at the pin (d6cc2dc2e495) says '\"AI\" shouldn't be used to generate code comments, commit messages, and Gitlab comments': text submitted to Mesa must be the person's own.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 docs/submittingpatches.rst line 67 and lines 73-77; the staged part on the MR template is left out (process detail)")
hold("WLD24",OOS+" (AGENTS.md's no-AI directories)")
hold("WLD25",OOS+" (what a Turnip merge request for the A830 must carry; the project prepares none). Its point for a bug report is in WLL1")
fold("WLD26",12,"D",{"fact":"A Mesa bug report goes to gitlab.freedesktop.org `mesa/mesa` work items, after trying a newer Mesa (ideally main); the template asks for `inxi -GSC -xx`, which a phone cannot run, so a report from this phone gives the device, GPU, Android version, the Turnip build's Mesa version and commit and the kernel driver (KGSL), plus DXVK or Wine versions, with logs attached.","label":"[doc]","source":None},
     "report only: expert/mesa/02 section 11 (the template is on GitLab, not in the tree)")
# ---- Mesa 03 slice (WM)
hold("WMD1",OOS+" (dates of Mesa's AI rules; WLD5 holds the rule that matters)")
hold("WMD2",OOS+" (the function chain of Turnip's shader compile, report only)")
fold("WMD3",12,"D",{"fact":"A Mesa build with `NDEBUG` (a release build) compiles out NIR validation, the `NIR_DEBUG` switches and `NIR_SKIP` (`#ifndef NDEBUG` blocks in `src/compiler/nir/nir.h` and `nir.c`, pin d6cc2dc2e495). A Turnip zip for a phone is most likely a release build, so it validates no NIR and ignores `NIR_DEBUG`.","label":"[doc]; [inferred] (phone builds are release builds)","source":None},
     "src: mesa@d6cc2dc2e495 src/compiler/nir/nir.h lines 5384-5399 and 5578-5580 (#ifndef NDEBUG around NIR_SKIP and the debug switches)")
for x in ["WMD4","WMD5","WMD6","WMD7"]: hold(x,OOS+" (NIR API and float-control changes that matter to whoever ports a Turnip patch stack)")
hold("WMD8",OOS+" (NIR_DEBUG switches of debug builds only; D12.83 says release builds lack them)")
hold("WMD9",OOS+" (ir3's unfused multiply-add; no chain line or test rests on it)")
hold("WMD10",OOS+" (a NIR optimisation pass)")
fold("WMD11",12,"D",{"fact":"ir3 lowers every 64-bit integer and double operation (`lower_int64_options` and `lower_doubles_options` with all bits set, `src/freedreno/ir3/ir3_compiler.c`, pin d6cc2dc2e495): under Turnip the A830 runs no native 64-bit float or integer operation.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 src/freedreno/ir3/ir3_compiler.c lines 185-186; the staged line's other ir3 options (unroll limit, samples, fquantize, 16-bit ALU, divergence) are left out as compiler internals")
hold("WMD12",OOS+" (ir3's optimisation loop)")
hold("WMD13",OOS+" (Turnip's SPIR-V options)")
fold("WMD14",12,"D",{"fact":"At the end of `tu_spirv_to_nir()` (`tu_shader.cc`, Mesa pin d6cc2dc2e495) Turnip lowers to software floating point every shader whose float controls preserve fp32 denormals (`tu_nir_lower_softfloat32()`) and every shader that uses 64-bit floats (`tu_nir_lower_softfloat64()`). It offers `shaderDenormPreserveFloat32` only when drirc `tu_enable_softfloat32` is set ('vkd3d-proton cannot emulate it itself', `tu_device.cc`), which Mesa's defaults set for engine `vkd3d` since `b92f7c17da` (merged 14 Nov 2025), so in V30's base of 25 Apr 2026 too.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_shader.cc lines 294-300, tu_device.cc lines 1059-1062, 00-turnip-defaults.conf (vkd3d engine); b92f7c17da committed 2025-11-14; "+V30B+": tu_shader.cc line 280 and src/util/00-mesa-defaults.conf line 1428 carry the same")
fold("WMD15",12,"D",{"fact":"Turnip's pipeline-cache UUID (`tu_device_get_cache_uuid()`, `tu_device.cc`, Mesa pin d6cc2dc2e495) is a BLAKE3 hash of the driver's build id, the low 32 bits of the chip id (fuse bits dropped), `uche_trap_base` and Turnip's compiler options; `nir_serialize()` writes no format version of its own.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 src/freedreno/vulkan/tu_device.cc lines 113-132")
hold("WMD16",OOS+" (NIR's unit tests)")
fold("WMD17",12,"D",{"fact":"`TU_DEBUG=nir` (`TU_DEBUG_NIR`, `tu_util.cc`; used in `tu_spirv_to_nir()`, Mesa pin d6cc2dc2e495) prints Turnip's NIR straight out of SPIR-V to stderr, and it is not compiled out of release builds, unlike `NIR_DEBUG`.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_util.cc (the nir entry), tu_shader.cc lines 236-239 (no NDEBUG guard)")
# ---- Mesa 04 slice (WN)
hold("WND1",OOS+" (NIR changes of late Nov 2026)")
hold("WND2",OOS+" (which parts of Turnip Mesa's runtime implements, report only)")
hold("WND3","out of scope as a separate line: generic device-creation checks of Mesa's runtime (report only); the Android-strict consequence for DXVK is in D12.136 and L12.32")
hold("WND4",OOS+" (entry-point generation)")
hold("WND5",OOS+" (a runtime workaround layer Turnip does not use)")
hold("WND6",OOS+" (dynamic-state bookkeeping)")
fold("WND7",12,"D",{"fact":"On KGSL, Turnip registers `vk_kgsl_sync_type` and a timeline built on it with `vk_sync_timeline_get_type()` (`tu_knl_kgsl.cc`), so Mesa's runtime runs the device in emulated-timeline mode and `VK_QUEUE_SUBMIT_MODE_DEFERRED` (`get_timeline_mode()`, `vk_device.c`): timeline semaphores are emulated in user space from binary syncs. So at Mesa's pin (d6cc2dc2e495) and in Mesa main of 25 Apr 2026, V30's base.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_knl_kgsl.cc lines 2190-2192, src/vulkan/runtime/vk_device.c lines 51-70 and 225-235; "+V30B+": tu_knl_kgsl.cc line 1839 the same")
fold("WND8",12,"D",{"fact":"In Mesa's deferred submit mode a submit whose timeline wait has no signal yet stays queued and is submitted later, with the queue lock held, from inside another thread's `vkQueueSubmit2` or host semaphore signal (`vk_device_flush()`, called from `vk_queue.c` and `vk_semaphore.c`, Mesa pin d6cc2dc2e495); so on KGSL a hang can be a missing host signal rather than a GPU fault.","label":"[doc]; [inferred] (a hang from a missing signal)","source":None},
     "src (the callers): mesa@d6cc2dc2e495 vk_device.c line 372, vk_queue.c lines 1177 and 1249, vk_semaphore.c line 411; the lock and the hang reading are the report's (expert/mesa/04 section 7)")
fold("WND9",12,"D",{"fact":"`MESA_VK_ENABLE_SUBMIT_THREAD` is read only in the assisted-timeline case (`vk_device.c`, Mesa pin d6cc2dc2e495), and Turnip never calls `vk_device_enable_threaded_submit()`, so on KGSL the variable has no effect; `MESA_VK_ABORT_ON_DEVICE_LOSS` aborts at the first device loss.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 src/vulkan/runtime/vk_device.c lines 233-247 and 448; no vk_device_enable_threaded_submit under src/freedreno")
hold("WND10",OOS+" (what the runtime's stage hash covers, report only)")
fold("WND11",12,"D",{"fact":"`VK_ENABLE_PIPELINE_CACHE=false` (read in `vk_pipeline_cache_create()`, `src/vulkan/runtime/vk_pipeline_cache.c`, Mesa pin d6cc2dc2e495) clears no cache: it drops the in-memory object set of every runtime pipeline cache, Turnip's own included, and with it disk-cache lookups and the application's cache blobs, so every pipeline compiles again, while new objects are still written to the disk cache.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 vk_pipeline_cache.c lines 359-375 (lookup needs object_cache), 430-452 (add still writes the disk cache), 661-670")
fold("WND12",12,"D",{"fact":"A pipeline-cache blob an application hands to Mesa's runtime is loaded only if its header's vendor id, device id and `pipelineCacheUUID` match the device (`vk_pipeline_cache_load()`, `vk_pipeline_cache.c`, Mesa pin d6cc2dc2e495); with Turnip's UUID hashing its build id (WMD15), a cache saved under one Turnip build is ignored by another.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 vk_pipeline_cache.c lines 650-660 (the header written from vendorID, deviceID, pipelineCacheUUID) and vk_pipeline_cache_load")
hold("WND13",OOS+" (TU_DEBUG=dynamic, a switch for Turnip's own render-pass code)")
hold("WND14",OOS+" (a pNext-walking rewrite)")
fold("WND15",12,"D",{"fact":"Turnip exposes `VK_KHR_swapchain` only when built with a window-system platform (`TU_USE_WSI_PLATFORM`, `tu_device.cc`, Mesa pin d6cc2dc2e495), and `MESA_VK_WSI_PRESENT_MODE` (`fifo`, `relaxed`, `mailbox`, `immediate`) is read by Mesa's own WSI (`wsi_device_init()`, `src/vulkan/wsi/wsi_common.c`): the variable acts only where Mesa's WSI presents.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_device.cc lines 160 and 190, src/vulkan/wsi/wsi_common.c lines 279-290")
fold("WND16",12,"D",{"fact":"The drirc option `vk_xwayland_wait_ready`, which the phone's DirectX 12 probe printed as `vk_xwayland_wait_ready=false` (2 Dec 2026), was an option of Mesa's own WSI until `41c9070e3a` ('vulkan/wsi/util: purge vk_xwayland_wait_ready', merged 4 Jul 2026): Mesa main of 25 Apr 2026, V30's base, still declares it (`src/util/driconf.h`), and Mesa main at the pin (d6cc2dc2e495) has it nowhere.","label":"[doc]; [F7] (the probe's line)","source":None},
     "src and repo: no match in mesa@d6cc2dc2e495; the 5 Dec clone: git log -S finds 41c9070e3a (committed 2026-07-04), not an ancestor of 642bed9eba, whose src/util/driconf.h line 474 declares it; kit/wine/results/2026-12-02-d3d12-probe-1.txt line 33. Corrected: the staged line inferred that something other than Mesa reads it; V30's own Mesa base still has the option")
hold("WND17",OOS+" (Mesa's frame pacer, used only by RADV)")
hold("WND18",OOS+" (diagnosis switches for Turnip developers; WND9 holds the KGSL part)")
held("WND19","D12.54","src: mesa@d6cc2dc2e495 515a6b045b3 committed 2026-11-25; D12.54 already holds that no Turnip offers descriptor heaps, the only point for the phone; the vk_memory_budget helpers are runtime internals")
# ---- Mesa 05 slice (WO)
fold("WOD1",12,"D",{"fact":"Turnip tries KGSL before DRM: `tu_enumerate_devices()` (`src/freedreno/vulkan/tu_knl.cc`, Mesa pin d6cc2dc2e495) opens `/dev/kgsl-3d0` and falls through to the DRM back ends ('msm', 'virtio_gpu') only when that node does not exist (ENOENT). On an Android phone with KGSL, as the Fold 7, every Turnip runs its KGSL back end.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_knl.cc lines 371-390 and 409-449; the staged part on emulated syncs is held by WND7")
fold("WOD2",12,"D",{"fact":"Mesa main's device table (`src/freedreno/common/freedreno_devices.py`, pin d6cc2dc2e495) lists the Adreno 830 as `0x44050001` ('# KGSL') and as `0xffff44050000` and `0xffff44050001`, whose `0xffff` fuse field matches any (`dev_id_compare()`, `freedreno_dev_info.c`); the Adreno 831 (`0x44050100`) shares the entry. So both A830 chip revisions, 0x44050000 and 0x44050001, get the same `CHIP.A8XX` entry: 12 MiB GMEM, 6 CCUs, 3 slices, tile alignment 96 × 32, 32 VSC pipes, 32 KiB compute shared memory.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 freedreno_devices.py lines 1569-1588, freedreno_dev_info.c lines 25-37. Twin: QDD9 (held as this line). For Turnip, L11.26's revision question changes nothing")
held("WOD3","D12.9","src: mesa@d6cc2dc2e495 freedreno_devices.py lines 1421-1428 (a8xx_base supports_double_threadsize = False); D12.9 already holds 64 lanes only upstream; the texel and SSBO limits are internals")
hold("WOD4",OOS+" (Turnip's memory-type order; no chain line rests on it)")
fold("WOD5",12,"D",{"fact":"Turnip decides LRZ once, when it creates the device: `use_lrz = !TU_DEBUG_START(NOLRZ)` (`tu_device.cc`, at Mesa's pin d6cc2dc2e495 and in Mesa main of 25 Apr 2026, V30's base), so `nolrz` present at start turns LRZ off for the whole device for the session.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_device.cc line 3279; "+V30B+": tu_device.cc line 3115 the same. The staged part on the reserved descriptor set is left out (internals)")
fold("WOD6",12,"D",{"fact":"Turnip reports a GPU hang at the next fence, semaphore or queue-idle wait, not at the submit (`vk_device_check_status()`); on KGSL its log lines are 'GPU faulted or hung' (per queue, from `KGSL_PROP_GPU_RESET_STAT`) and 'submit failed' (`tu_knl_kgsl.cc`, Mesa pin d6cc2dc2e495), and a reset KGSL reports as an innocent context's does not lose the device.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_knl_kgsl.cc lines 1756 and 1955-1977. Corrected: the staged 'KGSL timestamp wait failed' is not in the pinned tree (the wait errors read 'KGSL pending sync wait failed' and 'KGSL sync FD wait failed'), so it is left out")
hold("WOD7",OOS+" (KGSL's single queue priority; no chain line proposes hiprio)")
hold("WOD8",OOS+" (a second queue emulated only for Android's own framework, not GameNative)")
held("WOD9","WOD19","src: mesa@d6cc2dc2e495 tu_device.cc line 1984 (logNonDefaultOptions = TU_DEBUG(STARTUP)); the point for the phone, that TU_DEBUG=startup logs the non-default drirc options, is WOD19, folded here; the rest is build-time internals")
fold("WOD10",12,"D",{"fact":"Mesa's drirc parser (`src/util/xmlconfig.c`, pin d6cc2dc2e495) takes any drirc option from an environment variable of the same name (`os_get_option(name)`) and, when a conf entry sets the same option, keeps the environment's value ('ATTENTION: option value of option %s ignored.'). So a variable such as `tu_autotune_algorithm=prefer_gmem` would override Turnip's DXVK and vkd3d `prefer_sysmem` entry.","label":"[doc]; [inferred] (that GameNative's Environment field passes such a variable)","source":None},
     "src: mesa@d6cc2dc2e495 src/util/xmlconfig.c lines 431 and 1053-1089. Twin: QDD6 (held as this line)")
fold("WOD11",12,"D",{"fact":"Turnip's drirc defaults at Mesa's pin (`src/freedreno/vulkan/00-turnip-defaults.conf`, d6cc2dc2e495), by engine: DXVK up to 2.3.0 gets out-of-bounds indirect UBO loads; 'DXVK|vkd3d' gets fast border colours for undefined formats, round-to-nearest-even texture coordinates, alpha-to-coverage emulation and `tu_autotune_algorithm` `prefer_sysmem`; 'vkd3d' adds `tu_enable_softfloat32` and `tu_dont_reserve_descriptor_set`, and SSBO emulation for VKD3D-Proton's Unreal Engine 5 application versions. Mesa main of 25 Apr 2026, V30's base, kept Turnip's entries in `src/util/00-mesa-defaults.conf`, prefer_sysmem and the vkd3d softfloat32 among them.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 00-turnip-defaults.conf lines 1-70 (engine_versions 0:8400896 = 2.3.0); "+V30B+": src/util/00-mesa-defaults.conf lines 1386-1428. GameNative's default DXVK 2.4.1 is above 2.3.0, so GTA V gets no OOB UBO option")
fold("WOD12",12,"D",{"fact":"Drirc `tu_restrict_subgroup_size_64` ('Restrict subgroup size to 64 (instead of a max of 128) to work around games assuming desktop GPU 32/64 sizes', `tu_drirc_gen.py`) turns `expose_double_threadsize` off (`tu_device.cc`); it came with `4c03db9ec8` ('tu: Disable 128-wide subgroups on No Man's Sky', merged 27 May 2026), after V30's base of 25 Apr 2026 and before V38's of 19 Oct.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_drirc_gen.py lines 105-107, tu_device.cc line 1789, 00-turnip-defaults.conf (No Man's Sky); 4c03db9ec8 committed 2026-05-27")
fold("WOD13",12,"D",{"fact":"Turnip's default GPU heap (Mesa pin d6cc2dc2e495; `os_gpu_heap_size_calculate()` in `src/util/os_misc.h`, with drirc `heap_memory_percent` 0, the heuristic) is 25 % of RAM up to 1 GiB, 50 % up to 4 GiB, else 75 %, rounded down to a MiB and capped by the GPU's address-space size (`tu_get_system_heap_size()`); its memory budget reports at most 90 % of available system memory (`tu_get_budget_memory()`). `heap_memory_percent` is a fraction from 0.0 to 1.0, despite its name.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 src/util/os_misc.h lines 162-188, src/util/driconf.h lines 511-513, tu_device.cc lines 2160-2187")
fold("WOD14",12,"D",{"fact":"Drirc `tu_override_uncached_as_cache_coherent` serves uncached host allocations from cached-coherent memory when possible, 'Only useful under x86 emulation where memory accesses tend to be atomic' (`tu_drirc_gen.py`, Mesa pin d6cc2dc2e495); it came with `103887766c` (merged 8 May 2026), is off by default and set by no conf entry, and V30's base of 25 Apr 2026 lacks it.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_drirc_gen.py lines 99-101; no 'uncached' in 00-turnip-defaults.conf; 103887766c committed 2026-05-08")
held("WOD15","QDD7","the same os_get_android_option() fallback, staged twice; QDD7 folded here. Its example is wrong: debug.mesa.tu.autotune.algorithm is 32 characters and is cut to 31 in Mesa's PROP_NAME_MAX buffer (QDD8)")
fold("WOD16",12,"D",{"fact":"`TU_DEBUG_FILE` can change only 19 Turnip flags while running (`tu_runtime_debug_flags`, `tu_util.cc`): nir, nobin, sysmem, gmem, forcebin, layout, nolrz, nolrzfc, perf, flushall, syncdraw, rast_order, unaligned_store, log_skip_gmem_ops, 3d_load, fdm, noconcurrentresolves, noconcurrentunresolves, nobinmerging. A runtime flag also set in `TU_DEBUG` stays as `TU_DEBUG` set it, and Turnip warns 'TU_DEBUG_FILE is set (…), but TU_DEBUG is also set. Any runtime options (…) set in TU_DEBUG cannot be changed at runtime.' So at Mesa's pin (d6cc2dc2e495) and in Mesa main of 25 Apr 2026, V30's base.","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_util.cc lines 50-57 and 129-160; "+V30B+": tu_util.cc lines 68-76 and 146 the same. Twins: QDD16, QDD17 (held as this line)",
     [{"id":"O12.5","how":"refined","note":"which flags TU_DEBUG_FILE can change, and that a flag in TU_DEBUG is pinned"}])
hold("WOD17",OOS+" (Turnip's GPU tracepoints, report only; no plan uses them)")
hold("WOD18",OOS+" (tessellation buffer sizes)")
fold("WOD19",12,"D",{"fact":"`TU_DEBUG=startup` (Mesa pin d6cc2dc2e495) logs the parsed TU_DEBUG flags, the back end chosen ('Found compatible device'), probe failures and every drirc option not at its default (`logNonDefaultOptions`, `tu_device.cc`).","label":"[doc]","source":None},
     "src: mesa@d6cc2dc2e495 tu_util.cc lines 134-135, tu_knl.cc lines 390 and 513, tu_device.cc line 1984. The staged advice (flushall then syncdraw; sysmem against gmem) is left out: S12.8 holds it. Twin: WOD9 (held as this line)")
fold("WOD20",12,"D",{"fact":"Every known Adreno firmware can, after preemption, resume an indirect buffer that straddles a 4 GiB boundary from the wrong address. Mesa's workaround, `118ec7f45b1` (merged 25 Aug 2026; 'TODO don't do this workaround when newer FW comes out'), took effect on KGSL only with `df911094d36` (passing `KGSL_MEMFLAGS_FORCE_32BIT` to the kernel), and `cc656a6ce1e` limited it to IB1 buffers because low-4-GiB placement of shader-read data broke A8xx rendering; both merged 12 Nov 2026. By base date V30 (25 Apr), V38 (19 Oct), V39 (7 Nov) and faux123 (Mesa of 4 Sep) lack it on KGSL, and R3 and a Banners-AIO of 24 Nov or later have it.","label":"[doc]; [inferred] (each build, by its base date)","source":None},
     "src: mesa@d6cc2dc2e495 git log for the three commits (committed 2026-08-25, 2026-11-12, 2026-11-12), tu_device.h line 748, tu_knl_kgsl.cc lines 342-350; the builds' bases from D12.28, D12.29, D12.31, D12.60, D12.62")
held("WOD21","D12.10","src: mesa@d6cc2dc2e495 git log (9dea49d1334, 1da50a1b940, e984ef294ea committed 2026-10-08; baa85bd0782 2026-11-21); D12.10 and D12.69 already hold these dates")
for x in ["WOD22","WOD23","WOD24"]: hold(x,OOS+" (Turnip's command-stream internals)")
# ---------------- LOGIC ----------------
fold("QLL1",19,"L",{"from":"QLD5, D19.14, L19.4","therefore":"NFL Street's driver A/B in Dolphin (S19.3) changes six Dolphin code paths besides the driver: depth format, depth range, primitive restart, staging memory, readback copies and the colour work-around. A picture or speed difference between the arms is not evidence about either driver until those are ruled out."},
     "follows from QLD5 and D19.14 (six Qualcomm Vulkan rows, none for Turnip); refines L19.4, which names two of them. Twin: QDL3 (held as this line). QLD4, staged as a grounds, is held as D19.14",
     [{"id":"L19.4","how":"refined","note":"all six work-arounds the Turnip arm drops"}])
fold("QDL1",12,"L",{"from":"WOD10, QDD7, D12.42","therefore":"In GameNative a Turnip option is changed only through the container's Environment: Turnip reads TU_DEBUG from the variable, which GameNative always sets, drirc options from variables before its built-in defaults, and an Android property only when the variable is unset. The property route of S12.9 is for apps without an Environment field, Banana Native and Dolphin."},
     "follows from WOD10 and QDD7 (both checked at mesa@d6cc2dc2e495) and D12.42; QDD5 and QDD6, its staged grounds, are held as D12.42 and WOD10")
fold("QDL2",12,"L",{"from":"WOD16, WOD5, L12.10","therefore":"A live LRZ A/B on V30 in GameNative cannot be run: GameNative puts nolrz into TU_DEBUG for gen8 names (L12.10), a flag set in TU_DEBUG cannot change through TU_DEBUG_FILE, and nolrz at start turns LRZ off for the whole device. Each LRZ arm needs its own session, on a driver without the forced nolrz."},
     "follows from WOD16 and WOD5 (checked at the pin and at V30's Mesa base) and L12.10; QDD16 and QDD17 are held as WOD16")
held("QDL3","QLL1","the same reading (Dolphin on Turnip drops its Qualcomm work-arounds, so the A/B changes Dolphin's own paths), staged twice; QLL1 folded here")
fold("VCL1",14,"L",{"from":"VCD11, C14.4, D14.1","therefore":"In C14.4's ladder the step from 2.4.1-gplasync to gplasync 2.7.1-1 is the first to require maintenance5, and 3.x the first to require maintenance6. If DXVK hides the adapter at that step ('Skipping:' in its log, D14.1), suspect the Turnip build (one built Android-strict for API level 34 or lower), not the DXVK version."},
     "follows from VCD11 (checked at dxvk@736e80bedeb4 and mesa@d6cc2dc2e495), C14.4 and D14.1 (DXVK 2.7+ logs a refused adapter as 'Skipping:', dxvk_device_filter.cpp line 55). Staged grounds VBD2 (outside this list) is replaced by D14.1; the staged message 'Device does not support required feature' is replaced by DXVK's own 'Skipping:'",
     [{"id":"C14.4","how":"refined","note":"a refusal at the 2.7 or 3.x step points at the Turnip build"}])
held("VCL2","L14.10","the same reading: DXVK holds no memory down on the phone and the low-memory killer is the limit (L14.10, C14.7); its grounds VCD2 is held as D14.14")
fold("VCL3",14,"L",{"from":"VCD8, L14.4, L14.21","therefore":"On Turnip without maintenance10, DXVK 3.x keeps the ordinary image copy inside render passes: of its tiler work it brings what L14.4 names (image barriers kept and mapped memory cached from 3.0), not the input-attachment copy. So 3.x on today's Turnip is judged against 2.4.1-gplasync by measurement from a cool start, as C14.4's ladder does, not by its tiler features."},
     "follows from VCD8 and L14.4. Corrected: the staged 'so 3.x on today's Turnip is 2.6's tiler path plus the timeline semaphores of 2.5' contradicts L14.4, which credits 3.0 with kept image barriers and cached mapped memory; the line keeps only what VCD8 shows")
fold("WLL1",12,"L",{"from":"WLD2, WLD5, WLD23, WLD26, C3.5, D12.52","therefore":"Mesa's CI does not run an A8xx, so a Turnip fault seen only on the Fold 7 reaches Mesa only through a report that carries the phone's own run: the owner files it, in the owner's own words, with the test named, the Turnip build's Mesa commit and the KGSL version (still unread, D12.52); a session can only draft notes for it."},
     "follows from WLD2, WLD5, WLD23 (checked at mesa@d6cc2dc2e495), WLD26 (report only), C3.5 and D12.52; WLD25, a staged grounds, is held (it is about merge requests)")
fold("WLL2",12,"L",{"from":"WLD15, D12.67, L12.3","therefore":"An A830 fix in Mesa main reaches a 26.3.x release only if its commit carries `Fixes:` with a commit hash, `Backport-to:` or the older `Cc: mesa-stable`, or if it is backported by hand; a fix without one waits for Mesa 27.0, as L12.3's private-memory fix does."},
     "follows from WLD15 (checked at bin/pick/core.py) and D12.67, L12.3")
fold("WLL3",12,"L",{"from":"WLD21, WOD11, D12.61","therefore":"GTA V gets no game-specific Turnip setting: Turnip's drirc defaults have no GTA V entry, so only the DXVK and vkd3d engine entries apply to it (prefer_sysmem among them), and any other Turnip option is set by hand: C12.7's switches, or a drirc variable (WOL2)."},
     "follows from WLD21 and WOD11 (checked at 00-turnip-defaults.conf) and D12.61; the staged grounds WLD19 is held (review practice), so its clause on per-game numbers is left out")
fold("WLL4",12,"L",{"from":"WLD20, D12.60, D12.20, L12.4","therefore":"Upstream turned concurrent binning off by default on 14 May 2026, for performance in desktop games, after V30's base of 25 Apr: V30 bins concurrently because it predates that commit, not because the A830 needs it."},
     "follows from WLD20 (checked: 5529f15f31b committed 2026-05-14) and D12.60; refines L12.4's account of V30")
hold("WML1","rests on held lines (WMD4, WMD5, WMD6: NIR API changes, out of scope) and is about porting community patch stacks, which the project does not do; L12.6 already dates builds by base")
fold("WML2",12,"L",{"from":"WMD14, WMD11, C15.2","therefore":"On Turnip, GTA V Enhanced's VKD3D-Proton shaders run in software fp32 wherever they ask for preserved fp32 denormals, and any shader with 64-bit floats in software fp64, both far slower than native arithmetic [inferred]. Whether Enhanced's shaders do either is unmeasured (WMO1); it would show as a compile or GPU-time cost on Turnip, Enhanced's only driver (C15.2)."},
     "follows from WMD14 and WMD11 (checked at mesa@d6cc2dc2e495; true at V30's base too) and C15.2. Left out: the staged 'the Qualcomm driver has no such path in this note', which no source shows; D15.8 is not needed")
fold("WML3",12,"L",{"from":"WMD3, WMD17, D12.24","therefore":"A shader miscompile on a phone's Turnip cannot be traced with NIR's checks or NIR_SKIP, which release builds lack; on the phone only TU_DEBUG=nir's dump remains, and a real diagnosis needs a debug build of the same Mesa commit."},
     "follows from WMD3 and WMD17 (checked at the pin) and D12.24; WMD8, a staged grounds, is held (it is WMD3's debug-only switches)")
fold("WNL1",12,"L",{"from":"WND7, WND8, WND9, L14.14, D15.20, D14.23","therefore":"Every Turnip on this phone emulates timeline semaphores in user space and submits in deferred mode, so DXVK 2.5 and later and VKD3D-Proton, which signal timelines per submit, run on that emulation. With V30's zero-timeout KGSL wait (D15.20), the sync path is the most likely place for a Turnip-only stall or hang in GTA V [inferred], and no submit-thread switch changes it."},
     "follows from WND7 and WND9 (checked at the pin and at V30's base), WND8, L14.14, D15.20 and D14.23 (2.5's timelines; the staged D14.21 is the tag list)",
     [{"id":"L14.14","how":"refined","note":"on KGSL every Turnip emulates the timelines, in deferred submit mode"}])
fold("WNL2",12,"L",{"from":"WND11, WND12, WMD15, D3.21, C3.7","therefore":"A driver swap in GameNative most likely costs a full shader recompile: Turnip's cache UUID changes with each build, so pipeline caches saved under the old build are not loaded, and `VK_ENABLE_PIPELINE_CACHE=false` is no reset. As in Banana Native (D3.21, C3.7), the first session after any driver change is a warm-up, not a measurement."},
     "follows from WND11, WND12 and WMD15 (checked at the pin), D3.21 and C3.7")
fold("WOL1",12,"L",{"from":"WOD13, WOD10, D12.56","therefore":"The probe's 11,327 MB is Turnip's default heap: 0.75 × 15,103 MiB = 11,327.25, rounded down to 11,327 MiB. It confirms D12.56's reading that the probe ran on Turnip, and shows the figure is a policy value in MiB, not a measured limit; `heap_memory_percent` set as an environment variable would move it."},
     "arithmetic checked: 15,103 × 0.75 = 11,327.25; the probe file (kit/wine/results/2026-12-02-d3d12-probe-1.txt line 37) prints 'video memory 11327 MB'; WOD13 checked at os_misc.h",
     [{"id":"D12.56","how":"refined","note":"the 11,327 figure is Turnip's 75 % heap rule, to the MiB"}])
fold("WOL2",12,"L",{"from":"WOD10, WOD12, WOD11, C12.5, L12.5, D12.60, D12.62","therefore":"Turnip takes every drirc option from an environment variable, so a GameNative container's Environment can most likely set them [inferred]: C12.5's 64-lane test gets a second form on V38 (base 19 Oct 2026) and later, `tu_restrict_subgroup_size_64=true`, and the DXVK and vkd3d `prefer_sysmem` default can be overridden per container. V30's base (25 Apr 2026) predates the subgroup option, so there FD_DEV_FEATURES (L12.5) stays the only route."},
     "follows from WOD10, WOD12 and WOD11 (checked at the pin) and C12.5, L12.5, D12.60, D12.62",
     [{"id":"C12.5","how":"refined","note":"a second 64-lane route on V38 and later, a drirc variable"}])
fold("WOL3",12,"L",{"from":"WOD20, L12.6, D12.60, D12.69","therefore":"Builds based before 12 Nov 2026 run on KGSL without the indirect-buffer rollover workaround, a rare fault after preemption that no test targets: one more reason, beside the private-memory and wait fixes, for L12.6's Banners-AIO of 24 Nov or later as the test arm."},
     "follows from WOD20 (checked: both KGSL commits merged 2026-11-12) and L12.6, D12.60, D12.69",
     [{"id":"L12.6","how":"refined","note":"also the KGSL rollover workaround of 12 Nov 2026"}])
fold("WOL4",12,"L",{"from":"QDD7, QDD8, WOD10, D12.42, O12.6","therefore":"Banana Native and Dolphin have no Environment field, but Mesa reads a `debug.mesa.*` property for any option no variable sets, TU_DEBUG and drirc options alike, so a Turnip in those apps could take switches through `adb shell setprop`, if Samsung's SELinux lets the app read debug properties (O12.6's open question) and the name fits Mesa's buffer: `debug.mesa.tu.debug` does, `debug.mesa.tu.autotune.algorithm` (32 characters) is looked up cut to 31."},
     "follows from QDD7, QDD8 and WOD10 (checked at os_misc.c and xmlconfig.c), D12.42 and O12.6. Corrected: the staged grounds WOD15 is held as QDD7, and its example name is too long for the buffer, so the line names the limit")
# ---------------- OPEN ITEMS ----------------
fold("QLO1",19,"O",{"the missing data":"Which Vulkan version each Turnip the owner might load in Dolphin reports.","how to get it":"Dolphin's log line 'Using Vulkan 1.{}, supported: …' and the driver block, per driver.","needs":"phone","we expect":"Vulkan 1.4 from every current Turnip for this chip: Turnip reports 1.4 on generation 7 and later (D14.3), and the Banners-AIO zip's meta.json says 1.4.368 (D19.54); so Dolphin reads the driver ID and classes it as Turnip [inferred].","it decides":"QLD2"},
     "the log line checked at dolphin@44f6a703cbf2 VulkanContext.cpp line 216")
held("VCO1","O14.1","O14.1 already asks whether each driver passes DXVK's required rows (maintenance5 and 6 among them) by a capability report or DXVK's 'Skipping:' line; the D3D9 part rests on VCD6, held as out of scope; maintenance10 on V30 is VCD8's question, answered for upstream Turnip")
fold("VCO2",12,"O",{"the missing data":"Whether a single Vulkan extension or feature can be hidden from Turnip for a test without a new build, and how.","how to get it":"Read GameNative's graphics settings and wrapper for the extension blacklist (container Graphics settings), and Turnip's TU_DEBUG names for feature switches.","needs":"GameNative's source; the phone","we expect":"Whole extensions most likely yes, single features no: GameNative (master of 5 Dec 2026) passes the container's `blacklistedExtensions` to the wrapper as `WRAPPER_EXTENSION_BLACKLIST` (`XServerScreen.kt` lines 7118–7119) [doc]; whether the wrapper hides them from the game, and where 1.4.1's menu shows it, are unread [inferred].","it decides":"D14.4: whether a feature A/B, such as multi-draw on and off, can be run on Turnip without a new build"},
     "src: the GameNative clone of 5 Dec 2026 (7230fa92a): XServerScreen.kt lines 7118-7119, GraphicsTab.kt line 654; the staged 'we expect' was missing and is written from this read")
held("QDO1","O12.6","O12.6 already asks whether Turnip takes switches from debug.mesa.tu.debug without root, by test 9 with adb")
fold("WLO1",12,"O",{"the missing data":"The phone's KGSL version, and a fault reproduced on a current Turnip (Mesa main, or a Banners-AIO of 24 Nov 2026 or later), which a Mesa report needs.","how to get it":"adb logcat under a current Turnip, as in O12.6, then the fault's test on that build.","needs":"phone, adb, owner","we expect":"No fault to report yet: no game has run on Turnip here (C12.12), and the KGSL version is unread (D12.52) [inferred].","it decides":"WLL1, C3.5"},
     "the staged item; 'we expect' written from C12.12 and D12.52")
fold("WMO1",12,"O",{"the missing data":"Whether VKD3D-Proton 3.1 asks for preserved fp32 denormals (SPIR-V `DenormPreserve` 32) in GTA V Enhanced's shaders on Turnip, which would make Turnip run them in software floating point.","how to get it":"Read VKD3D-Proton 3.1's DXIL and DXBC to SPIR-V path for when it emits `DenormPreserve`; on the phone, `TU_DEBUG=nir` for a few of Enhanced's pipelines, looking for the soft-float calls.","needs":"upstream source; game running","we expect":"No basis: whether Enhanced's shaders ask for preserved fp32 denormals is unread.","it decides":"WML2"},
     "the staged item; 'we expect' written: nothing read decides it")
fold("WNO1",12,"O",{"the missing data":"Which component reads `vk_xwayland_wait_ready` in GameNative's stack, and what `false` does there.","how to get it":"Search V30's tree (mesa-tu8 at d185f62a24), Mesa's X11 window-system code at V30's base and the wrapper's source for the name.","needs":"upstream source","we expect":"Most likely V30's own Mesa, whose base still has the option (WND16), and only if Turnip presents through Mesa's X11 window system there [inferred]; GameNative's Kotlin and Java code (master of 5 Dec 2026) does not name it [doc].","it decides":"WND16, L14.12: whether the probe's set-up holds a presentation setting that matters for GTA V's pacing"},
     "grep of the GameNative clone (7230fa92a) app/src: no vk_xwayland_wait_ready; 'we expect' rewritten after WND16's correction")
fold("WOO1",12,"O",{"the missing data":"What the Fold 7's KGSL reports to Turnip: UBWC mode, the GPU address-space size, the ray-tracing fuse, cached-coherent memory, whether the dma-buf heap opens.","how to get it":"`TU_DEBUG=startup` in a GameNative container on a current Turnip, then the log's probe lines and 'Found compatible device'; the same run shows the non-default drirc options (WOD19).","needs":"phone, adb, owner","we expect":"UBWC 5 (O12.6) and the fuse on (D12.73) [inferred]; cached-coherent memory and the dma-buf heap have no basis.","it decides":"D12.73, WOD13, WOD14"},
     "the staged item; 'we expect' written from O12.6 and D12.73")
fold("WOO2",12,"O",{"the missing data":"Whether `tu_restrict_subgroup_size_64=true` in GameNative's Environment gives V38 64-lane subgroups.","how to get it":"One DirectX 12 probe on V38 with the line, reading the wave lanes, beside O12.1's V38 run.","needs":"phone, owner","we expect":"64 lanes [inferred]: the option exists in Mesa main from 27 May 2026 and V38's base is of 19 Oct (WOD12); whether its gen8 stack turns 128-wide waves on past it is unread.","it decides":"WOL2, C12.5"},
     "the staged item; 'we expect' written from WOD12 and D12.62")


# ---------------- REVISION after the concurrent fold of 5 Dec (twins now in the chain) ----------------
def drop(sid):
    global D
    D=[d for d in D if d.get("staged")!=sid]
def get(sid):
    return [d for d in D if d.get("staged")==sid][0]
CF="the chain gained it while this list was decided (concurrent fold of 5 Dec 2026)"
for sid,same,chk in [
 ("WLD20","D12.111","src: mesa@d6cc2dc2e495 git show 5529f15f31b (committed 2026-05-14); D12.111 holds the commit, the date and the drirc toggle; "+CF),
 ("WLD15","D12.97","src: mesa@d6cc2dc2e495 bin/pick/core.py; D12.97 holds the trailers and their order, D12.116 that untagged fixes are on no branch; "+CF),
 ("WMD3","D12.83","src: mesa@d6cc2dc2e495 src/compiler/nir/nir.h #ifndef NDEBUG; D12.83 and D12.98 hold it; "+CF),
 ("WMD15","D12.101","src: mesa@d6cc2dc2e495 tu_device_get_cache_uuid(); D12.101 holds the same hash inputs; "+CF),
 ("WOD16","D12.154","src: mesa@d6cc2dc2e495 tu_util.cc lines 69-76; D12.154 lists the same 19 flags and D12.174 the warning; "+CF),
 ("WOD2","D12.168","src: mesa@d6cc2dc2e495 freedreno_devices.py; D12.168 holds the same entry and chip ids; "+CF),
 ("WOD1","D12.133","src: mesa@d6cc2dc2e495 tu_knl.cc tu_enumerate_devices(); D12.133 holds that a phone's Turnip opens /dev/kgsl-3d0 and runs the KGSL back end; the ENOENT fall-through to DRM changes nothing on a KGSL phone; "+CF),
 ("WOD13","D15.7","src: mesa@d6cc2dc2e495 os_misc.h lines 162-188, tu_device.cc lines 2175-2187 (90 %); D15.7 holds the 75 % heap and the 90 % budget, D12.148 the heap and D12.149 heap_memory_percent"),
 ("WLD2","D12.99","src: mesa@d6cc2dc2e495 src/freedreno/ci/ (expectation files for A200-A750, none A8xx); D12.91 and D12.99 hold that no A8xx runs in Mesa's CI; "+CF),
 ("WLD21","D15.22","src: mesa@d6cc2dc2e495 00-turnip-defaults.conf (15 application entries, no GTA V); D15.22 holds 'no GTA V entry', D12.88 and D12.115 the engine entries"),
 ("WND15","D12.137","src: mesa@d6cc2dc2e495 tu_device.cc lines 160 and 190, wsi_common.c lines 279-290; D12.137 holds that an Android Turnip has no swapchain of its own and D14.27 that MESA_VK_WSI_PRESENT_MODE acts only where Mesa's WSI presents; "+CF),
 ("QDD1","D13.112","src: fex@efe2bb7c6373 Source/Windows/ARM64EC/Module.cpp ProcessInit, Source/Windows/WOW64/Module.cpp BTCpuProcessInit; D13.112 holds the same; "+CF),
 ("QDD2","D13.119","src: fex@efe2bb7c6373 Source/Common/Config.cpp GetVar(EnvMap, \"FEX_\" #enum); D13.119 holds that every FEX_<OPTION> variable is read, last; "+CF),
 ("WOL1","D12.148","arithmetic checked (15,103 x 0.75 = 11,327.25); D12.148 holds the rule, the arithmetic and the refinement of D12.56; its staged 'heap_memory_percent would move it' does not hold for V30 (D12.149: the option came on 1 Jun 2026); "+CF),
 ("QDL2","L12.37","L12.37 draws the same step from D12.174, D12.154 and O12.5: an LRZ comparison through TU_DEBUG_FILE is impossible on a 'gen8' driver in GameNative, and each arm needs a driver without the forced nolrz; "+CF),
 ("WNL2","L12.28","L12.28 draws the same step from D12.101: each driver arm's first session recompiles every pipeline; WND11 (VK_ENABLE_PIPELINE_CACHE=false is no reset) stands as its own data line; "+CF),
 ("VCL1","L12.32","L12.32 draws the same step from D12.136 and D14.2: a Turnip built at platform-sdk-version 34 or lower cannot run DXVK 2.7 and later; VCD11 adds the 3.0 date for maintenance6 as data; "+CF),
]:
    drop(sid); held(sid,same,chk)
for sid,same in [("QDD16","D12.154"),("QDD17","D12.154"),("QDD9","D12.168")]:
    d=get(sid); d["same_as"]=same; d["checked"]=d["checked"].replace("WOD16","D12.154 (WOD16's twin)").replace("WOD2","D12.168 (WOD2's twin)")
drop("WLL3"); hold("WLL3","its step is already in the chain: D15.22 (no GTA V entry in Turnip's defaults) and L12.24 (only the container's variables override the DXVK and vkd3d engine defaults); its grounds WLD21 is held as D15.22, so it adds nothing")

# trimmed or re-grounded folds
d=get("VCD11"); d["link"]=14
d["cells"]["fact"]="DXVK has required `maintenance5` since 2.7 (`5fa2adc9`) and `maintenance6` since 3.0 (`9ca8f647`) (`src/dxvk/dxvk_device_info.cpp`, pin 736e80bedeb4); 2.4.1 enables `maintenance5` only when the driver offers it."
d["checked"]="src: dxvk@736e80bedeb4 src/dxvk/dxvk_device_info.cpp lines 1073-1074 (required), 5fa2adc9 first in v2.7, 9ca8f647 first in v3.0; v2.4.1 dxvk_adapter.cpp lines 406-408 (optional). The staged Mesa half (Android-strict hides both below API 35) is left out: D12.136 holds it"
d["marks"]=[{"id":"D14.2","how":"refined","note":"maintenance6 required from DXVK 3.0, maintenance5 from 2.7"}]
d=get("VCD8")
d["cells"]["fact"]="Since DXVK 3.0 (`ec9111c0`, 'Potential tiler optimization … Needs maintenance10 to not regress performance') image copies inside a render pass may be drawn with input attachments, but only when the device has `dynamicRenderingLocalRead` and `maintenance10` (`src/dxvk/dxvk_context.cpp`, pin 736e80bedeb4). Turnip lacks `maintenance10` (D12.109), also in Mesa main of 5 Dec 2026, so on Turnip DXVK 3.x keeps the ordinary copy."
d=get("WOD11")
d["cells"]["fact"]="Beside the 'DXVK|vkd3d' entries of D12.115, Turnip's drirc defaults at Mesa's pin (`src/freedreno/vulkan/00-turnip-defaults.conf`, d6cc2dc2e495) give DXVK up to 2.3.0 out-of-bounds indirect UBO loads, and the 'vkd3d' engine `tu_enable_softfloat32` and `tu_dont_reserve_descriptor_set`, plus SSBO emulation for VKD3D-Proton's Unreal Engine 5 application versions. Mesa main of 25 Apr 2026, V30's base, kept Turnip's entries in `src/util/00-mesa-defaults.conf`, prefer_sysmem and the vkd3d softfloat32 among them."
d["marks"]=[{"id":"D12.115","how":"refined","note":"the engine entries beyond DXVK|vkd3d, and where V30's base kept them"}]
d=get("WOD20")
d["cells"]["fact"]="Every known Adreno firmware can, after preemption, resume an indirect buffer that straddles a 4 GiB boundary from the wrong address. Mesa's workaround, `118ec7f45b1` (merged 25 Aug 2026; 'TODO don't do this workaround when newer FW comes out'), was limited to IB1 buffers by `cc656a6ce1e` (12 Nov 2026), because low-4-GiB placement of shader-read data broke A8xx rendering, and works on KGSL only from `df911094d36` (12 Nov 2026, D12.145). By base date V30 (25 Apr), V38 (19 Oct), V39 (7 Nov) and faux123 (Mesa of 4 Sep) lack it on KGSL, and R3 and a Banners-AIO of 24 Nov or later have it."
d["marks"]=[{"id":"D12.145","how":"refined","note":"what the workaround guards against, its first commit and the builds that have it"}]
d=get("WND7")
d["cells"]["fact"]="Because Turnip's KGSL timelines are emulated in Mesa's runtime (D12.147: `vk_sync_timeline_get_type()` over `vk_kgsl_sync_type`, `tu_knl_kgsl.cc`), Mesa runs the device in `VK_QUEUE_SUBMIT_MODE_DEFERRED` (`get_timeline_mode()`, `src/vulkan/runtime/vk_device.c`, pin d6cc2dc2e495), and so did Mesa main of 25 Apr 2026, V30's base."
d["marks"]=[{"id":"D12.147","how":"refined","note":"the submit mode that follows, and V30's base"}]
d=get("WOD5")
d["cells"]["fact"]="Turnip decides LRZ once, when it creates the device: `use_lrz = !TU_DEBUG_START(NOLRZ)` (`tu_device.cc`), as at the later commits of D17.41 also in Mesa main of 25 Apr 2026, V30's base; so `nolrz` present at start turns LRZ off for the whole device for the session."
d["marks"]=[{"id":"D17.41","how":"refined","note":"the same line at V30's base, decided once per device"}]
d=get("WND12"); d["cells"]["fact"]=d["cells"]["fact"].replace("(WMD15)","(D12.101)")
d=get("WOD10"); d["marks"]=[{"id":"L12.24","how":"refined","note":"any drirc option, tu_autotune_algorithm included, is taken from a variable of its own name"}]
d=get("QDD7")
d["cells"]["fact"]=d["cells"]["fact"].replace("(the level Mesa was built for, not the phone's)","(the level Mesa was built for, not the phone's; Mesa's default is 35, D12.134)")
d["marks"]=[{"id":"D12.150","how":"partly replaced","note":"the bare mesa. key is tried only in a build for Android API level below 33, so not in a build at Mesa's default of 35"}]
# logic re-grounded
d=get("WLL1"); d["cells"]["from"]=d["cells"]["from"].replace("WLD2,","D12.99,")
d=get("WLL2"); d["cells"]["from"]="D12.97, D12.116, D12.67, L12.3"
d=get("WLL4"); d["cells"]["from"]="D12.111, D12.60, D12.20, L12.4"
d=get("WML3"); d["cells"]["from"]="D12.83, WMD17, D12.24"
d=get("WOL2"); d["cells"]["from"]="WOD10, WOD12, WOD11, L12.24, C12.5, L12.5, D12.60, D12.62"
d=get("WOL4"); d["cells"]["from"]="QDD7, QDD8, WOD10, L12.35, D12.42, O12.6"
d=get("WOO1"); d["cells"]["it decides"]="D12.73, D15.7, WOD14"
EDITS=[{"edit":"L12.35","column":"from","old":"D12.150","new":"D12.150 (replaced), QDD7","why":"QDD7 partly replaces D12.150 (no bare mesa. key in a build for API 33 or later); L12.35's step, debug.mesa. first, still holds on QDD7"}]

# fill sources from slices
import re,os
base="/home/user/Compiler/chain-inbox/2026-12-04-queue/"
src={}
for f in ["expert-dolphin-link12","expert-dxvk-link12","expert-link12","expert-mesa-link12-02","expert-mesa-link12-03","expert-mesa-link12-04","expert-mesa-link12-05"]:
    for line in open(base+f+".md"):
        if line.startswith("| ") and re.match(r"\| [A-Z]{2}D\d+ \|",line):
            cells=[c.strip() for c in line.strip().strip("|").split(" | ")]
            src[cells[0]]=cells[4]
for d in D:
    if d.get("action")=="fold" and d["kind"]=="D":
        d["cells"]["source"]=src[d["staged"]]
order={"D":0,"L":1,"C":2,"O":3}
def key(d):
    k=d.get("kind")
    if not k:
        sid=d["staged"]; k=re.match(r"[A-Z]{2}([DLO])",sid).group(1)
    return order[k]
D.sort(key=key)
with open(OUT,"w") as fh:
    for d in D: fh.write(json.dumps(d,ensure_ascii=False)+"\n")
    for e in EDITS: fh.write(json.dumps(e,ensure_ascii=False)+"\n")
ids=[l.split("\t")[0] for l in open("/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-15.tsv")]
got=[d["staged"] for d in D]
print(len(ids),len(got),set(ids)-set(got),set(got)-set(ids),[x for x in got if got.count(x)>1])
