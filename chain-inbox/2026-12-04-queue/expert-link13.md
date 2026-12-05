# expert, link 13: FEX's two Wine modules, its defaults, and the Turnip option FEX sets by itself

> **Slice:** `expert-link13` · **Prefix:** `QE` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 10 of 11 data lines (src)

Two sections of the expert stack note on the Windows path, re-read at the pinned FEX and Mesa trees. The finding that matters: FEX sets `tu_override_uncached_as_cache_coherent=true` on the Unix side under Wine, but the Mesa commit that brought the option (`103887766cb`) was committed on 8 May 2026, after the Mesa main of 25 April that GameNative's default Turnip Gen8 V30 is built from, so on V30 FEX's setting most likely does nothing; the expert note left this as a lead. Also new: FEX under Wine never offers SVE, and the default values of the six options GameNative's presets touch.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3. Who translates what on the Windows path | [expert/01](../../expert/01-stack-on-the-fold7.md), section 3 | QED1–QED6 | D14.17 (ARM64EC against x86-64 DXVK on an AYN Thor), D2.9 (FEX presents no SVE; from a feature table) |
| 5. FEX sets a Turnip option for you | [expert/01](../../expert/01-stack-on-the-fold7.md), section 5 | QED7–QED11 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QED1 | FEX (pin `efe2bb7c6373`) is two DLLs under Wine: `Source/Windows/ARM64EC/libarm64ecfex.def` names `libarm64ecfex.dll` (64-bit, ARM64EC: exports `ProcessInit`, `ThreadInit`, `BeginSimulation`, `DispatchJump`, `NotifyMemoryAlloc` and the other memory hooks), and `Source/Windows/WOW64/libwow64fex.def` names `libwow64fex.dll` (32-bit code: the `BTCpu…` set, including `BTCpuSimulate` and `BTCpuProcessInit`) | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 3 | link 13: which FEX module a crash names tells 64-bit from 32-bit code (the Rockstar launcher's helpers) |
| QED2 | On the Fold 7 the DirectX 12 probe (2 Dec, Wine 7014) reported machine `0xaa64`, its own process as "x86-64 code, run by the emulator on ARM64", and the CPU as GenuineIntel "Oryon-1" with AVX and AVX2 yes and AVX-512F no | [F7] | repo | [expert/01](../../expert/01-stack-on-the-fold7.md), section 3; `kit/wine/results/2026-12-02-d3d12-probe-1.txt` | link 13: confirms the ARM64EC path; adds to D2.9 what FEX presents |
| QED3 | FEX under Wine never uses SVE: `Source/Windows/Common/CPUFeatures.cpp` sets `SupportsSVE128` and `SupportsSVE256` false "until wine/windows gain support for SVE context save/restore", so AVX runs on 128-bit Neon whatever the CPU offers | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 3 | link 13: refines D2.9 (which rested on a feature table): under Wine the question of the 8 Elite's SVE does not arise |
| QED4 | On an AYN Thor (Snapdragon 8 Gen 2) GameNative's DXVK 2.4.1 package was an x86-64 build translated by FEX; a native ARM64EC build was about 4 % slower in GTA V's benchmark pass 4 (41.0 and 40.5 fps against 42.1) though `dxvk-cs` fell from 39 % to 33.5 % of a core; whether GameNative's newer DXVK packages are ARM64EC is open | [other] | repo | [expert/01](../../expert/01-stack-on-the-fold7.md), section 3; `research/fps/notes/gtav-translation-stack.md`, row translation-stack-09 and open question 5 | link 14: held as D14.17; nothing new except the open question (QEO2) |
| QED5 | FEX's defaults at the pin (`FEXCore/Source/Interface/Config/Config.json.in`): `TSOEnabled` true, `Multiblock` true, `VectorTSOEnabled` false, `MemcpySetTSOEnabled` false, `HalfBarrierTSOEnabled` true, `VolatileMetadata` true | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 3 | link 13: FEX's own defaults equal GameNative's Intermediate preset on TSO (vector and memcpy TSO off); C7.3 keeps TSO and Multiblock on |
| QED6 | A DXVK A/B in GameNative can change two things at once, the DXVK version and whether DXVK's own code is translated by FEX, if one package is x86-64 and the other ARM64EC | [inferred] | report | [expert/01](../../expert/01-stack-on-the-fold7.md), section 3 | link 14: C14.4's one version per session should also record each package's architecture |
| QED7 | FEX's `SetupEnvironmentVariableValues()` (`Source/Windows/Common/EnvironmentVariablesHandling.cpp`, called from both modules' process start) sets `tu_override_uncached_as_cache_coherent=true` through Wine's `__wine_set_unix_env` when that variable is unset; the variable therefore lives on the Unix side and is not in the Windows environment a probe prints | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 5 | link 12, link 13: a Turnip option the container never shows |
| QED8 | In Mesa (pin `d6cc2dc2e495`) `tu_override_uncached_as_cache_coherent` is a drirc option, default false ("Only useful under x86 emulation where memory accesses tend to be atomic", `src/freedreno/vulkan/tu_drirc_gen.py`). When it is on and the device has cached-coherent memory, `tu_device.cc` records `preferred_uncached_as_cached_index`, and `tu_knl.cc` allocates each request whose flags are DEVICE_LOCAL, HOST_VISIBLE and HOST_COHERENT without HOST_CACHED as that cached-coherent type | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 5 | link 12: DXVK's and VKD3D's upload buffers become CPU-cached under FEX |
| QED9 | On KGSL, Turnip's `has_cached_coherent_memory` is probed with `kgsl_is_memory_type_supported()` using `KGSL_MEMFLAGS_IOCOHERENT` (`src/freedreno/vulkan/tu_knl_kgsl.cc`); if the kernel refuses, the option has no effect. It never affects Qualcomm's own driver | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 5 | link 12: whether the Fold 7's KGSL accepts IOCOHERENT is unread |
| QED10 | The Mesa option came in commit `103887766cb` (authored 1 May 2026, committed 8 May 2026) and moved to the generated drirc in `aa26be6ea94` (committed 2 Jun 2026); both are in the 26.2 branch point. FEX began setting it in `b7bfbc3fc` (8 May 2026, "Windows: Setup `tu_override_uncached_as_cache_coherent` inside of dlls") | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 5 (gives the author date 1 May) | link 12: a Turnip needs Mesa main of 8 May 2026 or later, or 26.2, for the option |
| QED11 | FEX's comment gives the reason: on ARM, uncached memory has "marked overhead due to atomic memory usage" because translated x86 code uses load-acquire and store-release accesses; the cost is that the GPU may have to snoop CPU cache lines | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 5 | link 13: why a Turnip that has the option may run GameNative titles faster on the CPU side [inferred] |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QEL1 | GameNative's default Turnip Gen8 V30 is Mesa main of 25 Apr 2026 plus 15 fork commits; the uncached override was committed on 8 May, so V30 most likely ignores FEX's `tu_override_uncached_as_cache_coherent` unless a fork commit carries it, while a Banners-AIO of late November or V38 on a newer base would honour it. A driver A/B in GameNative therefore also changes how DXVK's host-visible memory is mapped | QED7, QED8, QED10, D12.60 | link 12: adds a fourth difference to L12.4's list; O12.2 should note it |
| QEL2 | Under Wine, FEX's AVX is always 128-bit Neon pairs, so no Fold 7 measurement can depend on whether the Oryon cores have SVE | QED3, QED2, D2.9 | link 13: closes D2.9's "the SVE flag has not been read" for the Wine path |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QEO1 | Whether Turnip Gen8 V30's 15 fork commits include the uncached override | `git log` of StevenMXZ's mesa-tu8 at `d185f62a24` for `override_uncached` or `tu_drirc` | a PC | QEL1 |
| QEO2 | Whether GameNative's DXVK packages other than 2.4.1-gplasync are ARM64EC or x86-64 | Read the PE machine field of `d3d11.dll` in each package (`file` or `objdump -f`) | a PC | QED6, C14.4 |

## Corrections found

- `expert/01-stack-on-the-fold7.md`, section 5, says whether V30 contains `103887766cb` "is not known" and dates the commit 1 May 2026. That is its author date; it was committed to Mesa on 8 May 2026, after V30's Mesa base of 25 Apr (chain D12.60), so V30 lacks it unless its fork carries it. Staged as QED10 and QEL1.
