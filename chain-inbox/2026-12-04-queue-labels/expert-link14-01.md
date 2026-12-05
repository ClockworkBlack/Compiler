# expert, link 14: the stack note's map, how to check which layer ran, and what was moving at the pin

> **Slice:** `expert-link14-01` · **Prefix:** `JM` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (marked `src` or `repo`)

Most important: the DXVK log line that names the build's target CPU ("Build:") came with DXVK 2.5, so a log from GameNative's default 2.4.1-gplasync cannot show whether its DXVK was an x86-64 or an ARM64EC build; only the "DXVK:" version line is there. Second, two of the three Turnip KGSL commits the note lists as "in flux" landed on Mesa main on 3 Dec 2026, not 18 Nov (that is their author date). The rest was held: DXVK's log lines and log path (D14.31, D14.32, VPD7), Dolphin's driver-loading lines (QOD9), `TU_DEBUG=startup` (QDD17), the 1.3 gate (D14.1), GameNative's FEX builds (D16.7) and the heap-budget commit (WID12).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. Map | [expert/01](../../expert/01-stack-on-the-fold7.md), section 2 | nothing new: a map from layer to source folder and note | — |
| How to check | [expert/01](../../expert/01-stack-on-the-fold7.md), "How to check" | JMD1; the rest staged as VPD7 (the "Game:" and "DXVK:" lines), QOD9 (Dolphin's "Loading driver" lines), QDD17 (`TU_DEBUG=startup`) | D14.31, D14.32, D8.27 |
| In flux at the pin | [expert/01](../../expert/01-stack-on-the-fold7.md), "In flux at the pin" | JMD2; the heap-budget commit staged as WID12 | D14.1, D16.7 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JMD1 | DXVK's "Build: <target> <compiler> <version>" log line, printed at instance creation after "Game:" and "DXVK:" (`src/dxvk/dxvk_instance.cpp`; the target is meson's `cpu_family`, set in `meson.build` through `buildenv.h.in`), came with commit `8bca3646` ("Log build target and compiler used", 10 Nov 2024), first in tag v2.5 and not an ancestor of v2.4.1; so a log from a build on 2.4.1, as GameNative's default 2.4.1-gplasync most likely is, has no line naming its target, and whether its DXVK code is x86-64 (run by FEX) or ARM64EC cannot be read from its log. | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), "How to check" | link 14; adds to D14.32 and to the staged VPD7 (which lists the "Build:" line without its version); bears on C14.4 and QED6 (a DXVK A/B can change version and translation at once) |
| JMD2 | Mesa commits `1eda96238b` ("tu: use struct u_cnd_monotonic for timeline_cond", updating `kgsl_syncobj_wait()`) and `03cb1ebc72` ("tu: use mtx_t for submit_mutex"), both from merge request 47007 and both touching `src/freedreno/vulkan/tu_knl_kgsl.cc`, were written on 18 Nov 2026 but landed on Mesa main on 3 Dec 2026, the day of the pin (`d6cc2dc2e495`); no Mesa tag holds them yet. Their messages call them "More cross-platform friendly". | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), "In flux at the pin" | link 12; adds to D12.60 (V30's base of 25 Apr has neither) and D12.66 (26.3.2's queue) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| JML1 | To know whether a DXVK arm's code was translated by FEX, the DXVK log is not enough on 2.4.1-gplasync; the package itself (the PE machine type of its `d3d11.dll` and `dxgi.dll`) has to be read, or the comparison arm has to be 2.5 or newer on both sides | JMD1, QED6, C14.4 | link 14 (C14.4) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JMO1 | The machine type (x86-64 or ARM64EC) of the `d3d11.dll` and `dxgi.dll` in each DXVK package GameNative offers, 2.4.1-gplasync first | Read the PE header of each DLL from the container's system folders, or from GameNative's downloaded component archive, on a pc (`file` or `objdump -f`). Expected: x86-64 for 2.4.1-gplasync, as on the AYN Thor (QED4) | the phone or the component archive; a pc | whether a DXVK A/B (C14.4) also changes what FEX translates |

## Corrections found

- "In flux at the pin" dates `1eda96238b` and `03cb1ebc72` to 18 Nov; that is their author date. Both landed on Mesa main on 3 Dec 2026 (committer date, read at the pin), so a Mesa build of late November has neither. It dates `a5b7ecdf797` 23 Nov (author date); it landed on 25 Nov, as WID12 already says.
- The note calls the two 18 Nov commits "locking"; their messages describe a switch to Mesa's portable condition and mutex types, with the KGSL wait updated to check `thrd_success` and `thrd_timedout`, not a change of what is locked.
